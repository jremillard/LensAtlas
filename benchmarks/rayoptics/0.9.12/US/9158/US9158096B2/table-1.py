"""US9158096B2/table-1: telephoto lens, 10 elements, 44.65 mm, f/1.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 44.65 / 1.8
HALF_FIELD = 6.3

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (120.745, 2.667, (1.48749, 70.4)),  # 1
    (-354.036, 0.2, None),
    (28.549, 4.34, (1.497, 81.6)),
    (142.74, 0.1, None),
    (16.929, 5.32, (1.497, 81.6)),  # 5
    (84.29, 2.267, None),
    (96.687, 1.0, (1.6398, 34.6)),
    (12.245, 2.846, None),
    (15.672, 0.8, (1.83481, 42.7)),
    (8.858, 3.767, (1.7725, 49.6)),  # 10
    (40.68, 3.443, None),
    (508.805, 2.174, (1.834, 37.3)),
    (-10.478, 0.8, (1.8042, 46.5)),
    (11.136, 3.634, None),
    (0.0, 3.901, None),  # 15: stop
    (34.37, 0.8, (1.75211, 25)),
    (14.492, 2.33, (1.883, 40.8)),
    (-40.717, 7.0, None),
    (0.0, 1.1, (1.51633, 64.1)),
    (0.0, 2.351554, None),  # 20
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
