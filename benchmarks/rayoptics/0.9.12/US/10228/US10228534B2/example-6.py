"""US10228534B2/example-6: telephoto lens, 15 elements, 489.05 mm, f/4.12. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 489.05 / 4.12
HALF_FIELD = 2.53

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (303.613, 11.69, (1.54814, 45.8)),  # 1
    (-720.087, 95.0, None),
    (145.704, 14.21, (1.43387, 95.1)),
    (-228.748, 0.3, None),
    (-214.415, 3.5, (1.7495, 35.3)),  # 5
    (190.939, 2.0, None),
    (78.997, 14.38, (1.43387, 95.1)),
    (1108.619, 1.0, None),
    (54.119, 3.5, (1.738, 32.3)),
    (47.476, 66.65, None),  # 10
    (87.668, 4.79, (1.80809, 22.8)),
    (171.534, 2.0, (1.91082, 35.3)),
    (66.228, 7.96, None),
    (0.0, 24.52, None),  # 14: stop
    (76.142, 1.85, (1.90366, 31.3)),  # 15
    (75.6, 3.27, (1.53775, 74.7)),
    (778.003, 2.0, None),
    (123.763, 3.56, (1.84666, 23.8)),
    (-70.153, 1.61, (1.7725, 49.6)),
    (41.736, 3.54, None),  # 20
    (-68.635, 1.5, (1.91082, 35.3)),
    (-1082.263, 4.25, None),
    (-62.341, 2.4, (1.673, 38.1)),
    (-48.987, 31.15, None),
    (107.183, 8.24, (1.673, 38.1)),  # 25
    (-54.39, 1.8, (1.80809, 22.8)),
    (-153.673, 94.42, None),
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
