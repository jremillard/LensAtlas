"""US10746974B2/embodiment-1: telephoto lens, 16 elements, 294 mm, f/2.91. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 294 / 2.91
HALF_FIELD = 4.21

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (148.115, 10.72, (1.53775, 74.7)),  # 1
    (1742.774, 94.09, None),
    (58.521, 10.89, (1.437, 95.1)),
    (360.466, 1.47, None),
    (-10837.934, 1.2, (1.834, 37.34)),  # 5
    (65.782, 0.2, None),
    (54.916, 9.6, (1.437, 95.1)),
    (314.968, 5.14, None),
    (75.027, 3.6, (1.89286, 20.36)),
    (116.711, 0.15, None),  # 10
    (43.149, 1.4, (1.83481, 42.74)),
    (28.266, 10.81, (1.43875, 94.66)),
    (118.02, 5.24, None),
    (0.0, 3.7, None),  # 14: stop
    (305.965, 1.2, (1.603, 65.44)),  # 15
    (43.554, 14.06, None),
    (108.935, 1.2, (1.89286, 20.36)),
    (57.999, 4.12, (1.497, 81.54)),
    (-176.044, 4.42, None),
    (80.957, 3.88, (1.85025, 30.05)),  # 20
    (-63.793, 1.2, (1.62299, 58.16)),
    (28.277, 4.89, None),
    (-48.817, 1.2, (1.7725, 49.6)),
    (97.543, 3.71, None),
    (91.588, 3.07, (1.69895, 30.13)),  # 25
    (-97.081, 7.12, None),
    (55.208, 1.2, (1.94595, 17.98)),
    (38.877, 5.66, (1.66565, 35.64)),
    (1625.39, 3.0, None),
    (0.0, 2.2, (1.51633, 64.14)),  # 30
    (0.0, 59.46, None),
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
# From surface 29, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[28:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
