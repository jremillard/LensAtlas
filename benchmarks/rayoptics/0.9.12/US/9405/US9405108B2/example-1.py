"""US9405108B2/example-1: camera lens, 15 elements, 10 mm, f/2.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 16
EPD = 10 / 2.5
HALF_FIELD = 31.4

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (71.9343, 3.715, (1.62299, 58.16)),  # 1
    (0.0, 0.107, None),
    (39.2386, 1.148, (1.618, 63.33)),
    (19.4267, 3.886, None),
    (61.3212, 0.966, (1.71299, 53.87)),  # 5
    (23.6763, 5.903, None),
    (-30.5448, 0.858, (1.618, 63.33)),
    (81.9992, 15.342, None),
    (0.0, 0.971, (1.84661, 23.78)),
    (27.2828, 6.802, (1.72047, 34.71)),  # 10
    (-44.9101, 14.078, None),
    (35.6924, 3.256, (1.6727, 32.1)),
    (-164.3529, 5.921, None),
    (39.5138, 0.805, (1.497, 81.54)),
    (16.1272, 24.171, None),  # 15
    (0.0, 8.985, None),  # 16: stop
    (132.4478, 2.145, (1.497, 81.54)),
    (-25.7826, 0.776, None),
    (-27.4801, 0.536, (1.61772, 49.81)),
    (27.4801, 0.579, None),  # 20
    (103.8717, 2.379, (1.48749, 70.23)),
    (-16.3936, 0.473, None),
    (-12.5784, 0.649, (1.7725, 49.6)),
    (52.1011, 3.203, (1.497, 81.54)),
    (-18.137, 3.093, None),  # 25
    (252.4568, 4.204, (1.497, 81.54)),
    (-18.6515, 0.269, None),
    (52.7115, 2.898, (1.497, 81.54)),
    (-52.7115, 9.661, None),
    (0.0, 37.55, (1.51633, 64.14)),  # 30
    (0.0, 1.609, (1.50847, 61.19)),
    (0.0, 0.00281, None),
]

opm = OpticalModel()
opm.radius_mode = True
sm, osp = opm["seq_model"], opm["optical_spec"]
osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=HALF_FIELD, flds=[0.0, HALF_FIELD])
osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
sm.do_apertures = False
sm.gaps[0].thi = 1e10
for number, (radius, thickness, glass) in enumerate(ROWS, start=1):
    sm.add_surface([radius, thickness, *(glass or ())])
    if number == STOP:
        sm.set_stop()
opm.update_model()


def chief_ray_height(opm):
    """Height at the image, not a number if the ray is lost or misses the center of the stop."""
    fld = opm["optical_spec"]["fov"].fields[1]
    try:
        fld.aim_info = trace.aim_chief_ray(opm, fld, WAVELENGTH)
        ray, _, _ = trace.trace_base(opm, [0.0, 0.0], fld, WAVELENGTH)
    except TraceError:
        return math.nan
    pupil = abs(opm["analysis_results"]["parax_data"].fod.enp_radius)
    aimed = abs(float(ray[STOP][0][1])) < 1e-3 * pupil
    return abs(float(ray[-1][0][1])) if aimed else math.nan


lens = opm
out = {"f": lens["analysis_results"]["parax_data"].fod.efl}
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
