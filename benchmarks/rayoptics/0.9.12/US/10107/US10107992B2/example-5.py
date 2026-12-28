"""US10107992B2/example-5: telephoto lens, 18 elements, 294 mm, f/4.08. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 294 / 4.08
HALF_FIELD = 2.105

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (100.0, 6.3, (1.48749, 70.23)),  # 1
    (185.738, 30.22, None),
    (65.495, 8.86, (1.497, 81.61)),
    (182.775, 31.49, None),
    (102.065, 3.0, (1.834, 37.16)),  # 5
    (35.358, 9.46, (1.497, 81.61)),
    (353.069, 3.03, None),
    (50.366, 8.26, (1.437, 95.1)),
    (-127.828, 2.6, (1.7725, 49.6)),
    (68.292, 3.78, None),  # 10
    (60.689, 4.19, (1.80518, 25.46)),
    (184.94, 3.74, None),
    (0.0, 21.85, None),  # 13: stop
    (3189.272, 1.86, (1.84666, 23.78)),
    (-102.991, 1.0, (1.7725, 49.6)),  # 15
    (33.769, 22.0, None),
    (36.244, 1.5, (1.84666, 23.78)),
    (25.239, 5.84, (1.497, 81.61)),
    (-65.798, 3.29, None),
    (-231.178, 3.35, (1.80518, 25.46)),  # 20
    (-26.952, 1.0, (1.6968, 55.53)),
    (25.434, 3.38, None),
    (-44.292, 1.0, (1.58313, 59.38)),
    (58.276, 3.3, None),
    (47.386, 6.21, (1.64769, 33.79)),  # 25
    (-44.237, 1.5, (1.92286, 18.9)),
    (-72.107, 1.11, None),
    (55.076, 9.0, (1.69895, 30.13)),
    (-30.98, 1.5, (1.92286, 18.9)),
    (-100.926, 29.84, None),  # 30
    (0.0, 4.0, (1.51633, 64.14)),
    (0.0, 0.8, None),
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
