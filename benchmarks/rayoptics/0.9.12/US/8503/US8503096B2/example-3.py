"""US8503096B2/example-3: camera lens, 10 elements, 12.298 mm, f/1.86. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 12.298 / 1.86
HALF_FIELD = 41.3302

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (28.8727, 1.2, (1.83481, 42.7)),  # 1
    (11.2002, 5.7433, None),
    (39.1419, 1.2, (1.48749, 70.4)),
    (15.8172, 9.22, None),
    (40.1902, 5.8, (1.48749, 70.4)),  # 5
    (-17.3659, 0.25, None),
    (16.9963, 2.2344, (1.92286, 20.9)),
    (23.3304, 0.15, None),
    (14.2718, 0.9, (1.48749, 70.4)),
    (9.4987, 5.6, None),  # 10
    (0.0, 4.1422, None),  # 11: stop
    (-13.2003, 0.77, (1.90348, 23.3)),
    (54.1653, 3.555, (1.83481, 42.7)),
    (-16.7149, 0.15, None),
    (46.7482, 2.9861, (1.83481, 42.7)),  # 15
    (-37.7357, 1.51, None),
    (29.0412, 0.8, (1.84666, 23.8)),
    (15.1552, 5.1969, None),
    (27.8857, 3.8129, (1.719, 53.1)),
    (-71.1132, 16.556928, None),  # 20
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
