"""US8503096B2/example-4: camera lens, 8 elements, 16.489 mm, f/1.86. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 16.489 / 1.86
HALF_FIELD = 33.2665

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (417.2659, 1.4067, (1.48749, 70.4)),  # 1
    (15.9522, 16.89, None),
    (25.4124, 4.2, (1.79015, 47.8)),
    (-66.8989, 0.25, None),
    (13.2095, 1.2, (1.48749, 70.4)),  # 5
    (9.1361, 5.4163, None),
    (0.0, 4.71, None),  # 7: stop
    (-9.5345, 0.85, (1.63102, 31.7)),
    (43.3024, 4.4806, (1.73601, 53.8)),
    (-14.1059, 0.15, None),  # 10
    (143.1496, 2.8416, (1.83481, 42.7)),
    (-34.8374, 1.526, None),
    (33.3454, 0.77, (1.90426, 22.5)),
    (16.6838, 5.5536, None),
    (26.5504, 4.3884, (1.7725, 49.6)),  # 15
    (-106.122, 17.309407, None),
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
