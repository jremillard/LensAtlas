"""US10228534B2/example-1: telephoto lens, 16 elements, 392.55 mm, f/2.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 392.55 / 2.9
HALF_FIELD = 3.15

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (150.642, 16.15, (1.5927, 35.3)),  # 1
    (730.042, 100.0, None),
    (107.703, 14.79, (1.43387, 95.1)),
    (-328.442, 0.27, None),
    (-318.403, 3.0, (1.85478, 24.8)),  # 5
    (87.265, 3.08, None),
    (88.737, 12.63, (1.43387, 95.1)),
    (-1026.629, 35.0, None),
    (68.568, 6.1, (1.89286, 20.4)),
    (127.179, 5.0, None),  # 10
    (68.368, 2.3, (1.65412, 39.7)),
    (43.418, 1.15, None),
    (48.83, 7.97, (1.43387, 95.1)),
    (133.424, 7.57, None),
    (0.0, 5.89, None),  # 15: stop
    (-3151.717, 1.87, (1.91082, 35.3)),
    (61.271, 30.34, None),
    (97.234, 1.76, (1.92286, 20.9)),
    (63.011, 9.17, (1.56732, 42.8)),
    (-96.758, 1.07, None),  # 20
    (110.488, 4.14, (1.85025, 30.1)),
    (-106.157, 1.44, (1.59522, 67.7)),
    (36.77, 5.26, None),
    (-77.293, 1.47, (1.72916, 54.7)),
    (75.82, 4.11, None),  # 25
    (89.505, 10.0, (1.64769, 33.8)),
    (-216.973, 0.15, None),
    (77.954, 12.44, (1.738, 32.3)),
    (-58.563, 2.0, (1.80809, 22.8)),
    (0.0, 65.15, None),  # 30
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
