"""US11256062B2/example-1: camera lens, 17 elements, 87.82 mm, f/2.92. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 19
EPD = 87.82 / 2.92
HALF_FIELD = 13.84

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (96.836, 4.87, (1.76385, 48.5)),  # 1
    (-220.851, 0.55, None),
    (57.376, 6.34, (1.497, 81.5)),
    (-107.096, 0.03, None),
    (-106.162, 1.3, (1.72825, 28.5)),  # 5
    (38.926, 0.3, None),
    (42.516, 4.61, (1.59282, 68.6)),
    (-620.513, 0.15, None),
    (40.421, 2.85, (1.72916, 54.7)),
    (164.248, 1.76, None),  # 10
    (-277.848, 0.9, (1.8707, 40.7)),
    (25.829, 4.07, None),
    (-43.761, 0.85, (1.72916, 54.7)),
    (39.787, 3.03, (1.95906, 17.5)),
    (-524.319, 16.87, None),  # 15
    (132.128, 5.64, (1.58313, 59.4)),
    (-27.93, 1.05, (2.0509, 26.9)),
    (-42.695, 1.9, None),
    (0.0, 23.74, None),  # 19: stop
    (75.644, 0.95, (2.0509, 26.9)),  # 20
    (33.694, 5.84, (1.7725, 49.6)),
    (-62.013, 1.74, None),
    (45.773, 2.45, (1.72916, 54.7)),
    (136.036, 1.66, None),
    (74.978, 3.73, (1.8081, 22.8)),  # 25
    (-65.999, 1.0, (1.90043, 37.4)),
    (32.69, 17.63, None),
    (-28.701, 1.0, (1.738, 32.3)),
    (116.59, 0.15, None),
    (42.289, 6.84, (1.497, 81.5)),  # 30
    (-151.59, 20.02, None),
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
