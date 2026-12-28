"""US10228534B2/example-8: telephoto lens, 15 elements, 392 mm, f/2.92. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 392 / 2.92
HALF_FIELD = 3.16

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (385.526, 13.44, (1.51823, 58.9)),  # 1
    (-571.729, 77.0, None),
    (138.51, 20.2, (1.43387, 95.1)),
    (-239.954, 0.88, None),
    (-236.997, 4.45, (1.72047, 34.7)),  # 5
    (413.62, 1.96, None),
    (89.685, 13.98, (1.497, 81.5)),
    (401.26, 1.0, None),
    (73.362, 4.0, (1.51633, 64.1)),
    (55.381, 23.34, None),  # 10
    (676.714, 8.83, (1.80809, 22.8)),
    (-131.916, 2.5, (1.85025, 30.1)),
    (177.931, 57.54, None),
    (0.0, 6.99, None),  # 14: stop
    (389.162, 1.9, (1.83481, 42.7)),  # 15
    (50.248, 10.2, (1.59522, 67.7)),
    (-104.244, 21.3, None),
    (62.38, 4.41, (1.80518, 25.4)),
    (-125.782, 1.62, (1.62299, 58.2)),
    (29.348, 4.45, None),  # 20
    (-76.872, 1.5, (1.7725, 49.6)),
    (90.429, 3.4, None),
    (62.033, 5.17, (1.738, 32.3)),
    (-269.003, 11.3, None),
    (63.333, 7.28, (1.738, 32.3)),  # 25
    (-65.54, 1.5, (1.92286, 18.9)),
    (179.797, 60.88, None),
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
