"""US11467385B2/example-1: camera lens, 20 elements, 99.7 mm, f/2.92. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 17
EPD = 99.7 / 2.92
HALF_FIELD = 12.24

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (115.041, 4.96, (2.00069, 25.5)),  # 1
    (-298.226, 1.2, (1.53172, 48.8)),
    (40.529, 3.2, None),
    (76.747, 6.59, (1.59522, 67.7)),
    (-118.732, 0.15, None),  # 5
    (130.015, 7.45, (1.60311, 60.6)),
    (-46.212, 1.2, (2.00069, 25.5)),
    (-374.729, 0.2, None),
    (39.827, 6.48, (1.497, 81.5)),
    (-98.026, 1.0, None),  # 10
    (-142.559, 1.2, (1.83481, 42.7)),
    (33.718, 3.8, None),
    (-73.427, 1.2, (1.7432, 49.3)),
    (33.507, 4.63, (1.8081, 22.8)),
    (0.0, 21.24, None),  # 15
    (0.0, 0.2, None),
    (0.0, 1.11, None),  # 17: stop
    (328.213, 3.59, (1.61997, 63.9)),
    (-59.848, 22.07, None),
    (69.543, 4.29, (1.59522, 67.7)),  # 20
    (-76.731, 0.2, None),
    (61.23, 5.38, (1.603, 65.4)),
    (-38.999, 2.0, (1.76182, 26.5)),
    (-310.133, 1.0, None),
    (633.353, 1.2, (1.801, 35)),  # 25
    (27.848, 2.84, None),
    (35.158, 1.38, (1.48749, 70.2)),
    (40.315, 2.85, (1.48749, 70.2)),
    (165.151, 6.6, None),
    (-103.219, 4.57, (1.8081, 22.8)),  # 30
    (-24.96, 1.2, (1.48749, 70.2)),
    (44.976, 8.95, None),
    (-21.059, 1.2, (1.618, 63.3)),
    (-56.682, 0.2, None),
    (58.438, 4.39, (1.60311, 60.6)),  # 35
    (-447.212, 23.38, None),
    (0.0, 1.5, (1.51633, 64.1)),
    (0.0, 0.37, None),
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
