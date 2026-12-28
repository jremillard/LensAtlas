"""US11467385B2/example-4: camera lens, 20 elements, 97.07 mm, f/2.92. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 17
EPD = 97.07 / 2.92
HALF_FIELD = 12.56

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (74.79, 5.74, (1.91082, 35.3)),  # 1
    (-307.571, 1.62, (1.53775, 74.7)),
    (38.33, 1.9, None),
    (53.851, 7.31, (1.43875, 94.9)),
    (-93.659, 0.07, None),  # 5
    (59.55, 7.1, (1.43875, 94.9)),
    (-44.235, 0.95, (2.00069, 25.5)),
    (-164.661, 0.1, None),
    (43.409, 4.59, (1.497, 81.5)),
    (-86.408, 0.12, None),  # 10
    (-122.734, 0.97, (1.8515, 40.8)),
    (26.875, 3.96, None),
    (-59.975, 0.92, (1.6968, 55.5)),
    (28.933, 3.57, (1.85896, 22.7)),
    (229.535, 20.83, None),  # 15
    (0.0, 0.37, None),
    (0.0, 0.88, None),  # 17: stop
    (5369.938, 3.54, (1.59282, 68.6)),
    (-56.682, 33.88, None),
    (87.558, 4.96, (1.43875, 94.9)),  # 20
    (-53.346, -0.05, None),
    (40.433, 6.61, (1.43875, 94.9)),
    (-47.075, 1.19, (1.738, 32.3)),
    (-111.19, 0.22, None),
    (28.369, 1.81, (1.757, 47.8)),  # 25
    (20.367, 2.87, None),
    (33.781, 4.65, (1.6727, 32.1)),
    (-887.252, 2.88, (2.00069, 25.5)),
    (40.642, 3.91, None),
    (-48.362, 6.01, (2.00069, 25.5)),  # 30
    (-34.69, 2.5, (1.51823, 58.9)),
    (-172.798, 8.5, None),
    (-38.708, 1.33, (1.72916, 54.7)),
    (73.913, 0.18, None),
    (46.44, 5.51, (1.85478, 24.8)),  # 35
    (320.7, 25.0, None),
    (0.0, 1.5, (1.51633, 64.1)),
    (0.0, 0.38, None),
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
# From surface 36, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[35:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
