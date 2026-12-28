"""US9671597B2/embodiment-3: camera lens, 16 elements, 17.1 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 21
EPD = 17.1 / 4
HALF_FIELD = 14.1

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (172.744, 2.5, (1.788, 47.37)),  # 1
    (81.144, 0.78, None),
    (80.286, 9.17, (1.43875, 94.94)),
    (505.373, 0.2, None),
    (98.978, 2.5, (1.51742, 52.43)),  # 5
    (68.083, 0.96, None),
    (69.238, 10.05, (1.43875, 94.94)),
    (368.951, 0.2, None),
    (82.756, 9.61, (1.43875, 94.94)),
    (5833.436, 6.436, None),  # 10
    (-104.036, 2.0, (1.59522, 67.73)),
    (211.482, 0.2, None),
    (86.251, 7.34, (1.8, 29.84)),
    (-50.501, 2.0, (1.7432, 49.34)),
    (33.103, 61.795, None),  # 15
    (-46.42, 1.5, (1.603, 65.44)),
    (16.928, 2.36, (1.85026, 32.27)),
    (30.729, 62.699, None),
    (0.0, 1.0, (1.51633, 64.14)),
    (0.0, 0.9, None),  # 20
    (0.0, 3.5, None),  # 21: stop
    (75.345, 3.41, (1.497, 81.54)),
    (-86.106, 1.7, None),
    (70.964, 3.31, (1.497, 81.54)),
    (-117.159, 0.2, None),  # 25
    (41.75, 4.51, (1.497, 81.54)),
    (-45.32, 1.5, (1.834, 37.16)),
    (50.233, 1.71, None),
    (629.774, 1.5, (1.48749, 70.24)),
    (20.0, 5.48, (1.51742, 52.43)),  # 30
    (-63.386, 64.546, None),
    (0.0, 3.5, (1.51633, 64.14)),
    (0.0, 1.0, None),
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
