"""US11415813B2/example-1: camera lens, 16 elements, 80.45 mm, f/2.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 17
EPD = 80.45 / 2.9
HALF_FIELD = 15.05

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (266.663, 3.37, (1.92286, 18.9)),  # 1
    (-232.817, 0.29, None),
    (53.243, 3.94, (1.53775, 74.7)),
    (244.493, 2.26, None),
    (-206.031, 1.49, (1.8081, 22.8)),  # 5
    (38.707, 3.57, None),
    (113.993, 4.63, (1.6968, 56.5)),
    (-50.44, 1.49, (1.89286, 20.4)),
    (-79.587, 1.44, None),
    (35.848, 3.44, (1.72916, 54.7)),  # 10
    (237.265, 2.43, None),
    (-468.325, 1.18, (1.91082, 35.3)),
    (42.384, 2.3, None),
    (-133.981, 1.0, (1.883, 40.8)),
    (32.005, 3.56, (1.92286, 18.9)),  # 15
    (1478.063, 19.41, None),
    (0.0, 1.5, None),  # 17: stop
    (153.365, 3.63, (1.788, 47.4)),
    (-50.098, 0.2, None),
    (60.117, 5.67, (1.67, 57.3)),  # 20
    (-23.966, 1.21, (1.80518, 25.4)),
    (-68.247, 1.62, None),
    (-52.772, 4.32, (2.00069, 25.5)),
    (-23.931, 1.1, (1.7, 48.1)),
    (61.92, 25.48, None),  # 25
    (-20.736, 1.5, (1.963, 24.1)),
    (1853.066, 0.61, None),
    (147.374, 7.32, (1.788, 47.4)),
    (-32.824, 13.72, None),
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
