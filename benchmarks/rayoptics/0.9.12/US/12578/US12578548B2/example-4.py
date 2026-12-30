"""Wide-angle lens, 6 elements, 1.25 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.064  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    3: (-11.465, -0.0049716, -0.013752, 0.0068893, -2.0441e-06, -0.0012993, 0.00058492, -0.00012326, 1.3046e-05, -5.5682e-07),
    4: (-1.3085, 0.0044224, 0.15159, -0.4888, 0.94618, -1.1566, 0.92761, -0.47866, 0.14455, -0.019373),
    8: (0.53548, 0.010548, 0.0052425, -0.14553, 1.0809, -4.6988, 11.793, -16.901, 12.75, -3.9063),
    9: (0.8051, 0.20999, -1.7264, 5.6407, -11.616, 15.838, -14.278, 8.1885, -2.7107, 0.39589),
    10: (38.008, 0.047614, -1.2536, 3.9877, -7.6575, 9.4403, -7.4496, 3.5693, -0.91632, 0.092458),
    11: (-18.3, 0.026766, -0.22342, 0.53191, -0.76515, 0.71305, -0.43237, 0.16376, -0.034851, 0.0031528),
    12: (-7.6685, -0.0063759, 0.0067901, -0.0010052, -0.0037406, 0.0040951, -0.0022074, 0.00066037, -0.00010138, 6.1153e-06),
    13: (0.32716, 0.0072078, -0.00028498, 9.4986e-05, 0.0015807, -0.0016259, 0.00085981, -0.00025405, 3.9283e-05, -2.4464e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (9.549, 0.7, 1.73),  # 1
    (2.433, 1.414, None),
    (2.892, 0.55, 1.54),
    (0.931, 1.06, None),
    (56.378, 0.918, 1.96),  # 5
    (-5.237, 0.589, None),
    (0.0, 0.081, None),
    (5.401, 1.421, 1.54),
    (-2.209, 0.032, None),
    (-10.072, 0.4, 1.68),  # 10
    (1.959, 0.243, None),
    (1.728, 2.133, 1.54),
    (-2.632, 0.63, None),
    (0.0, 0.3, 1.52),
    (0.0, 1.0, None),  # 15
    (0.0, 0.4, 1.52),
    (0.0, 0.309, None),  # 17
]


def build(table, distance=1e10):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
    for i, (radius, thickness, index) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, index] if index else [radius, thickness])
        if i == min(STOP, len(table)):
            sm.set_stop()
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, *terms],  # starts with r^2
            )
    opm.update_model()
    return opm


def focal_length(opm):
    """1 / power, also if the last medium is not air."""
    return float(opm["analysis_results"]["parax_data"].fod.fl_obj)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
