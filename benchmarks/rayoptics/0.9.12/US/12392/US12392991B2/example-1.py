"""US12392991B2/example-1: camera lens, 15 elements, 85.4 mm, f/1.85. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 85.4 / 1.85
HALF_FIELD = 14.22

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (54.092, 5.36, (1.92286, 20.9)),  # 1
    (198.248, 3.02, None),
    (35.481, 5.48, (1.59522, 67.7)),
    (82.774, 0.6, None),
    (107.37, 1.8, (1.84666, 23.8)),  # 5
    (27.867, 3.28, None),
    (35.143, 8.0, (1.59522, 67.7)),
    (-96.723, 1.5, (1.85478, 24.8)),
    (5640.333, 2.02, None),
    (0.0, 2.0, None),  # 10: stop
    (-698.314, 1.0, (1.60311, 60.6)),
    (31.166, 9.49, None),
    (83.514, 1.1, (1.84666, 23.8)),
    (24.973, 5.36, (1.804, 46.5)),
    (-1796.766, 2.0, None),  # 15
    (-262.626, 2.91, (1.8081, 22.8)),
    (-41.46, 1.0, (1.62588, 35.7)),
    (58.693, 1.1, None),
    (157.2, 1.25, (1.84666, 23.8)),
    (74.459, 3.64, None),  # 20
    (32.506, 9.6, (1.56384, 60.7)),
    (-53.118, 9.28, None),
    (-46.134, 1.35, (1.83481, 42.7)),
    (64.875, 0.2, None),
    (55.064, 7.72, (2.00069, 25.5)),  # 25
    (-52.596, 4.45, None),
    (-25.396, 1.6, (1.58913, 61.1)),
    (-105.676, 12.0, None),
    (0.0, 1.5, (1.51633, 64.1)),
    (0.0, 0.4, None),  # 30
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
# From surface 28, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[27:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
