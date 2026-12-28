"""US10254520B2/example-1: camera lens, 18 elements, 82.58 mm, f/4.55. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 18
EPD = 82.58 / 4.55
HALF_FIELD = 14.57

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (71.463, 2.5, (1.84666, 23.8)),  # 1
    (53.64, 0.17, None),
    (54.383, 7.488, (1.49782, 82.57)),
    (351.083, 0.1, None),
    (103.602, 4.963, (1.48749, 70.31)),  # 5
    (-1689.645, 1.0, None),
    (77.466, 1.0, (1.6968, 55.52)),
    (31.428, 8.906, None),
    (-60.298, 1.0, (1.456, 91.36)),
    (86.778, 20.9, None),  # 10
    (45.641, 4.728, (1.84666, 23.8)),
    (-174.683, 8.745, None),
    (-70.155, 5.44, (1.456, 91.36)),
    (-54.126, 1.0, (1.78472, 25.64)),
    (243.505, 2.485, None),  # 15
    (-38.089, 1.0, (1.902, 25.26)),
    (-88.608, 12.633, None),
    (0.0, 1.0, None),  # 18: stop
    (64.422, 5.197, (1.49782, 82.57)),
    (-60.192, 0.1, None),  # 20
    (92.117, 1.646, (1.95, 29.37)),
    (26.483, 7.056, (1.62004, 36.4)),
    (-125.542, 25.494, None),
    (-34.179, 1.544, (1.68893, 31.16)),
    (-104.367, 0.155, None),  # 25
    (60.179, 4.668, (1.49782, 82.57)),
    (-70.045, 8.001, None),
    (407.807, 2.142, (2.00069, 25.46)),
    (-276.079, 23.789, None),
    (62.597, 2.0, (1.85026, 32.35)),  # 30
    (17.984, 7.208, (1.78472, 25.64)),
    (170.439, 3.275, None),
    (-35.863, 1.5, (1.90366, 31.27)),
    (-148.251, 38.461149, None),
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
