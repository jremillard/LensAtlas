"""US11307382B2/example-6: camera lens, 12 elements, 82.81 mm, f/1.86. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 82.81 / 1.86
HALF_FIELD = 14.64

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (173.807, 3.27, (1.618, 63.4)),  # 1
    (-818.806, 0.3, None),
    (39.895, 6.89, (1.497, 81.5)),
    (198.596, 6.01, None),
    (37.106, 4.3, (1.59282, 68.6)),  # 5
    (86.491, 1.58, None),
    (777.888, 1.2, (1.69895, 30.1)),
    (30.01, 14.19, None),
    (0.0, 4.15, None),  # 9: stop
    (110.133, 2.44, (1.90043, 37.4)),  # 10
    (-193.363, 1.41, None),
    (-229.105, 3.16, (1.92286, 20.9)),
    (-39.441, 1.0, (1.5927, 35.3)),
    (62.269, 2.24, None),
    (286.618, 0.8, (1.59349, 67)),  # 15
    (37.496, 1.78, None),
    (44.912, 4.04, (1.7725, 49.6)),
    (-135.082, 1.85, None),
    (-37.829, 1.4, (1.69895, 30.1)),
    (69.408, 2.06, None),  # 20
    (44.055, 10.78, (1.618, 63.4)),
    (-42.519, 10.88, None),
    (-27.659, 1.6, (1.5927, 35.3)),
    (-57.25, 14.515448, None),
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
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
