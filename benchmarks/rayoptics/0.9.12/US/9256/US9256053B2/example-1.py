"""Miniature camera lens, 5 elements, 4.254 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.21  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-4.5265501, 0.29190562, -0.18762778, 0.14614789, 0.0062258698, -0.047411334, -0.015296803),
    2: (10.000009, 0.013143486, 0.055103579, -0.15456611, 0.29475952, -0.33351121, 0.14510419),
    4: (-10.000009, 0.065247669, 0.035636174, 0.15095808, -0.58396935, 0.8163883, -0.35207862),
    5: (10.000009, 0.047123716, 0.042991079, 0.048513067, -0.10667783, 0.46743601, -0.24504978),
    6: (4.1238214, -0.12819542, -0.077877029, 0.25896284, -0.24813419, 0.064372891, 0.0),
    7: (-2.2808129, -0.1015961, -0.060452884, 0.11771751, -0.046497424, 0.02436782, 0.0),
    8: (0.0874605, 0.10782875, 0.064061724, -0.18937429, 0.19663116, -0.098025674, 0.014531885),
    9: (-2.5607581, 0.029513392, 0.10249242, -0.10926751, 0.044858286, -0.009987611, 0.00054216417),
    10: (-30.000009, -0.083910947, 0.039014527, -0.011950953, 0.0024345997, -0.00027593752, 1.2370228e-05),
    11: (-10.0000089, -0.090120872, 0.037461949, -0.012606655, 0.0024300184, -0.000241685, 9.3477167e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.25123, 0.49, 1.5434),  # 1
    (-85.9148, 0.091, None),
    (0.0, 0.0, None),
    (-23.50704, 0.273, 1.63551),
    (2.92397, 0.349, None),  # 5
    (-2.76774, 0.406, 1.63551),
    (-2.99031, 0.561, None),
    (-1.42223, 0.2, 1.5434),
    (-1.01454, 0.594, None),
    (14.88108, 0.2, 1.5434),  # 10
    (1.67926, 0.5, None),
    (0.0, 0.3, 1.5168),
    (0.0, 0.462, None),  # 13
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
