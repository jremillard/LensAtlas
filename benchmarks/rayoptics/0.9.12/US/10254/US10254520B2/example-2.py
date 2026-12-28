"""US10254520B2/example-2: camera lens, 16 elements, 79.99 mm, f/4.77. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 79.99 / 4.77
HALF_FIELD = 15.02

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (132.379, 5.582, (1.59319, 67.9)),  # 1
    (-141.786, 1.0, (1.95, 29.37)),
    (-289.688, 1.0, None),
    (260.411, 1.0, (1.603, 65.44)),
    (49.251, 4.145, None),  # 5
    (-183.001, 2.112, (1.84666, 23.8)),
    (-78.823, 5.929, None),
    (-76.924, 1.0, (1.49782, 82.57)),
    (114.526, 30.888, None),
    (39.151, 2.066, (1.7552, 27.57)),  # 10
    (61.977, 4.738, None),
    (-33.49, 3.682, (1.902, 25.26)),
    (-20.411, 1.0, (1.79504, 28.69)),
    (-96.289, 11.661, None),
    (0.0, 1.0, None),  # 15: stop
    (109.097, 3.528, (1.7859, 44.17)),
    (-101.454, 0.694, None),
    (120.761, 1.0, (1.834, 37.18)),
    (30.639, 6.308, (1.49782, 82.57)),
    (-110.561, 32.16, None),  # 20
    (-39.642, 1.0, (1.74077, 27.74)),
    (-60.559, 0.1, None),
    (49.953, 7.784, (1.59319, 67.9)),
    (-136.144, 1.0, None),
    (135.022, 1.0, (1.72, 43.61)),  # 25
    (45.084, 8.56, None),
    (151.175, 1.873, (1.84666, 23.8)),
    (-835.27, 38.079, None),
    (-29.388, 1.0, (1.456, 91.36)),
    (-45.581, 39.004766, None),  # 30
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
