"""US10228534B2/example-9: telephoto lens, 15 elements, 392.57 mm, f/2.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 392.57 / 2.9
HALF_FIELD = 3.15

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (253.206, 15.7, (1.53172, 48.8)),  # 1
    (-794.645, 80.0, None),
    (120.312, 19.13, (1.43387, 95.1)),
    (-255.664, 0.27, None),
    (-251.994, 4.3, (1.738, 32.3)),  # 5
    (185.815, 2.0, None),
    (78.093, 14.41, (1.43387, 95.1)),
    (395.372, 1.0, None),
    (65.333, 5.0, (1.738, 32.3)),
    (52.898, 55.75, None),  # 10
    (131.577, 5.85, (1.92286, 18.9)),
    (-173.016, 1.8, (2.001, 29.1)),
    (79.693, 5.11, None),
    (0.0, 31.55, None),  # 14: stop
    (84.346, 5.2, (1.76385, 48.5)),  # 15
    (-330.244, 1.5, (1.7876, 23.4)),
    (500.351, 6.03, None),
    (119.964, 5.15, (1.84666, 23.8)),
    (-81.582, 1.71, (1.6779, 55.3)),
    (38.192, 3.96, None),  # 20
    (-65.854, 1.63, (1.762, 40.1)),
    (131.367, 11.01, None),
    (595.238, 4.99, (1.51633, 64.1)),
    (-86.999, 10.16, None),
    (76.297, 10.02, (1.6134, 44.3)),  # 25
    (-60.967, 1.91, (1.92286, 18.9)),
    (-120.249, 66.01, None),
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
