"""US10107992B2/example-6: telephoto lens, 19 elements, 294 mm, f/4.08. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 294 / 4.08
HALF_FIELD = 2.11

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (100.0, 8.0, (1.48749, 70.23)),  # 1
    (190.479, 30.5, None),
    (275.922, 4.66, (1.497, 81.54)),
    (1341.851, 26.0, None),
    (96.636, 3.2, (1.83481, 42.71)),  # 5
    (58.2, 9.57, (1.497, 81.54)),
    (2218.64, 0.2, None),
    (76.585, 9.39, (1.43875, 94.93)),
    (-156.187, 2.6, (1.755, 52.32)),
    (163.211, 30.47, None),  # 10
    (204.208, 3.0, (1.691, 54.82)),
    (53.155, 6.0, (1.57135, 52.97)),
    (-239.111, 2.68, None),
    (0.0, 21.85, None),  # 14: stop
    (632.607, 2.03, (1.85478, 24.8)),  # 15
    (-95.464, 0.9, (1.755, 52.32)),
    (34.618, 22.0, None),
    (29.238, 1.85, (1.85478, 24.8)),
    (22.213, 6.0, (1.48749, 70.23)),
    (-96.295, 3.1, None),  # 20
    (100.398, 3.18, (1.85478, 24.8)),
    (-45.43, 0.9, (1.72916, 54.68)),
    (24.049, 3.79, None),
    (-34.481, 0.9, (1.6968, 55.53)),
    (46.16, 3.3, None),  # 25
    (57.204, 6.85, (1.603, 65.44)),
    (-28.719, 1.6, (1.834, 37.16)),
    (-56.678, 0.64, None),
    (48.06, 10.0, (1.6134, 44.27)),
    (-24.953, 1.5, (1.69895, 30.13)),  # 30
    (-83.25, 26.79, None),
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
