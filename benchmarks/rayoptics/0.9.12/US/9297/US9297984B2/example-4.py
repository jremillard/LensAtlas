"""US9297984B2/example-4: telephoto lens, 17 elements, 499.265 mm, f/4.06. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 499.265 / 4.06
HALF_FIELD = 1.3

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (226.165, 11.472, (1.48749, 70.23)),  # 1
    (1418.036, 11.054, None),
    (96.639, 22.959, (1.497, 81.54)),
    (-31790.114, 0.17, None),
    (3899.372, 3.401, (1.83481, 42.71)),  # 5
    (330.026, 37.415, None),
    (99.381, 3.401, (1.79952, 42.22)),
    (53.297, 19.514, (1.43875, 94.93)),
    (-481.418, 2.721, None),
    (194.345, 10.696, (1.7552, 27.51)),  # 10
    (-115.087, 3.402, (1.91082, 35.25)),
    (221.94, 3.949, None),
    (-344.287, 2.551, (1.7859, 44.2)),
    (2098.137, 27.211, None),
    (0.0, 10.204, None),  # 15: stop
    (481.059, 3.741, (1.84666, 23.78)),
    (-212.365, 0.17, None),
    (-187.876, 1.531, (1.80139, 45.45)),
    (65.157, 42.631, None),
    (67.689, 1.701, (1.92286, 18.9)),  # 20
    (37.526, 8.44, (1.58267, 46.42)),
    (-232.367, 0.17, None),
    (0.0, 5.102, None),
    (190.499, 5.102, (1.84666, 23.78)),
    (-81.096, 0.17, None),  # 25
    (-88.216, 1.531, (1.804, 46.57)),
    (42.496, 8.578, None),
    (-64.567, 1.361, (1.6968, 55.53)),
    (131.56, 5.612, None),
    (161.565, 5.77, (1.72342, 37.95)),  # 30
    (-139.595, 0.17, None),
    (94.408, 9.354, (1.51633, 64.14)),
    (-86.751, 66.647612, None),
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
