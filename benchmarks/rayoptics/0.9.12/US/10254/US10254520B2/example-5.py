"""US10254520B2/example-5: camera lens, 16 elements, 80 mm, f/4.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 80 / 4.1
HALF_FIELD = 14.93

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (143.937, 6.708, (1.59319, 67.9)),  # 1
    (-137.27, 1.0, (1.95, 29.37)),
    (-264.285, 1.0, None),
    (239.979, 1.0, (1.603, 65.44)),
    (50.245, 4.246, None),  # 5
    (-107.498, 2.354, (1.84666, 23.8)),
    (-65.315, 3.811, None),
    (-76.469, 1.0, (1.49782, 82.57)),
    (117.781, 28.09, None),
    (42.193, 2.805, (1.7552, 27.57)),  # 10
    (82.774, 4.486, None),
    (-33.017, 4.297, (1.902, 25.26)),
    (-20.221, 1.0, (1.79504, 28.69)),
    (-89.946, 13.553, None),
    (0.0, 1.0, None),  # 15: stop
    (174.374, 3.8, (1.7859, 44.17)),
    (-83.187, 0.1, None),
    (122.688, 1.0, (1.834, 37.18)),
    (31.155, 6.647, (1.49782, 82.57)),
    (-109.319, 34.099, None),  # 20
    (-35.609, 1.199, (1.74077, 27.74)),
    (-49.798, 0.1, None),
    (52.926, 7.0, (1.59319, 67.9)),
    (-96.479, 4.338, None),
    (210.716, 1.5, (1.72, 43.61)),  # 25
    (47.5, 18.107, None),
    (-105.559, 2.401, (1.84666, 23.8)),
    (-60.905, 22.75, None),
    (-27.59, 1.499, (1.456, 91.36)),
    (-43.138, 39.010736, None),  # 30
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
