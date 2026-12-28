"""US10107992B2/example-2: telephoto lens, 18 elements, 294.1 mm, f/4.08. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 294.1 / 4.08
HALF_FIELD = 2.115

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (152.697, 7.35, (1.48749, 70.23)),  # 1
    (635.66, 17.0, None),
    (65.873, 9.98, (1.497, 81.61)),
    (168.604, 22.65, None),
    (83.128, 3.0, (1.834, 37.16)),  # 5
    (39.401, 9.99, (1.497, 81.61)),
    (247.375, 0.2, None),
    (47.092, 9.09, (1.437, 95.1)),
    (-375.772, 2.5, (1.7725, 49.6)),
    (52.273, 16.34, None),  # 10
    (103.357, 4.29, (1.80518, 25.46)),
    (1037.201, 4.13, None),
    (0.0, 20.0, None),  # 13: stop
    (5156.932, 2.54, (1.85478, 24.8)),
    (-52.053, 0.9, (1.713, 53.87)),  # 15
    (28.7, 19.84, None),
    (30.889, 6.8, (1.497, 81.61)),
    (-37.936, 1.5, (1.85478, 24.8)),
    (-60.988, 3.1, None),
    (-230.987, 3.79, (1.85478, 24.8)),  # 20
    (-27.89, 1.0, (1.6968, 55.53)),
    (34.148, 3.37, None),
    (-44.563, 1.0, (1.58313, 59.38)),
    (32.47, 3.42, None),
    (43.045, 9.01, (1.64769, 33.79)),  # 25
    (-22.0, 1.6, (1.92286, 20.88)),
    (-88.862, 1.5, None),
    (72.0, 8.75, (1.5927, 35.31)),
    (-26.858, 1.7, (1.92286, 20.88)),
    (-40.716, 29.05, None),  # 30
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
