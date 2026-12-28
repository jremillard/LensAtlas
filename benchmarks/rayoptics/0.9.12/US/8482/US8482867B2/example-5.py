"""US8482867B2/example-5: camera lens, 8 elements, 49 mm, f/1.84. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 49 / 1.84
HALF_FIELD = 12.765

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (41.881, 4.04, (1.816, 46.62)),  # 1
    (-585.377, 0.1, None),
    (30.078, 4.81, (1.59282, 68.63)),
    (-105.483, 1.0, (2.00069, 25.46)),
    (124.383, 1.76, None),  # 5
    (0.0, 1.38, None),  # 6: stop
    (49.317, 1.0, (1.5927, 35.31)),
    (28.403, 2.24, None),
    (-65.163, 0.99, (1.51742, 52.43)),
    (21.202, 16.58, None),  # 10
    (61.511, 3.13, (1.7725, 49.6)),
    (-58.914, 0.1, None),
    (50.956, 3.37, (1.59282, 68.63)),
    (-57.226, 7.18, None),
    (-34.734, 1.0, (1.85026, 32.27)),  # 15
    (114.221, 8.98, None),
    (0.0, 0.65, (1.51633, 64.14)),
    (0.0, 0.85, None),
    (0.0, 0.82, (1.54424, 70.86)),
    (0.0, 0.76, (1.513, 61.08)),  # 20
    (0.0, 1.08, (1.54424, 70.86)),
    (0.0, 0.45, None),
    (0.0, 0.8, (1.507, 63.38)),
    (0.0, 0.75, None),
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
