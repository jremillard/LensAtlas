"""US11314066B2/example-6: camera lens, 16 elements, 72.1 mm, f/4.74. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 18
EPD = 72.1 / 4.74
HALF_FIELD = 17.16

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (829.7998, 3.542, (1.48749, 70.32)),  # 1
    (-352.7135, 0.2, None),
    (102.392, 1.7, (1.6727, 32.18)),
    (65.2892, 8.627, (1.497, 81.73)),
    (-4480.397, 2.0, None),  # 5
    (-331.7733, 1.0, (1.7725, 49.62)),
    (47.4606, 2.12, None),
    (45.4437, 2.785, (1.80518, 25.45)),
    (90.1171, 3.854, None),
    (-70.4901, 1.0, (1.67003, 47.14)),  # 10
    (34.7167, 3.536, (1.7552, 27.57)),
    (116.6754, 43.058, None),
    (100.8918, 3.65, (1.8061, 40.97)),
    (-72.8434, 0.2, None),
    (48.3355, 4.843, (1.497, 81.73)),  # 15
    (-53.3052, 1.443, (1.85026, 32.35)),
    (226.4472, 1.323, None),
    (0.0, 21.601, None),  # 18: stop
    (56.3197, 4.471, (1.5168, 63.88)),
    (-38.8956, 1.0, (1.801, 34.92)),  # 20
    (-92.0195, 2.0, None),
    (513.7755, 3.255, (1.85026, 32.35)),
    (39.1334, 11.246, None),
    (-52.5225, 4.182, (1.71736, 29.57)),
    (-30.1949, 16.489, None),  # 25
    (-25.8031, 1.873, (1.816, 46.59)),
    (-90.1071, 0.2, None),
    (139.7088, 3.802, (1.79504, 28.69)),
    (-94.4559, 38.321289, None),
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
