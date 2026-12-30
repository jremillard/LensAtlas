"""Wide-angle lens, 6 elements, 1.3 mm, f/2.29. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.064  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-56.9865, 0.20847, -0.18561, 0.12533, -0.059258, 0.019277, -0.0041955, 0.00058038, -4.5978e-05, 1.586e-06),
    2: (6.7255, 0.7047, -1.2129, 2.1778, -2.4837, 0.34027, 3.9049, -5.8594, 3.6465, -0.86453),
    3: (0.4512, 0.14024, -0.87697, 4.66, -15.34, 31.717, -41.001, 31.841, -13.613, 2.476),
    4: (0.3641, 0.032993, 1.3629, -12.033, 60.265, -182.09, 329.26, -346.12, 190.24, -39.494),
    6: (-5.5892, 0.050645, -1.0805, 19.378, -234.48, 1642.0, -6907.5, 16684.0, -20479.0, 8687.2),
    7: (2.7577, -0.1973, 1.1599, -12.481, 84.548, -361.32, 961.22, -1553.7, 1398.3, -539.0),
    8: (99.0, -1.0479, 2.1163, -8.1912, 38.27, -164.56, 465.59, -780.19, 694.92, -250.28),
    9: (-28.317, -0.38487, 0.34032, 0.74632, -3.0345, 4.5215, -3.3081, 0.92682, 0.16563, -0.10852),
    10: (-93.2371, -0.16653, -0.2011, 2.024, -5.2244, 7.3835, -6.3033, 3.2402, -0.92421, 0.11241),
    11: (-0.1644, -0.40293, 1.2501, -2.904, 4.6926, -5.0128, 3.4793, -1.4863, 0.35107, -0.034894),
    12: (-2.4354, -0.13034, -0.065319, 0.11174, -0.062691, 0.019376, -0.0036134, 0.00040455, -2.4849e-05, 6.3263e-07),
    13: (-2.2034, -0.1986, 0.080176, -0.015028, 0.00016685, 0.00029975, -1.2873e-05, -6.4511e-06, 9.0771e-07, -3.683e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-2.2413, 0.3848, 1.55),  # 1
    (3.2436, 0.7655, None),
    (1.7573, 0.4218, 1.68),
    (1.5469, 0.5502, None),
    (0.0, 0.01, None),  # 5
    (2.0069, 0.7773, 1.55),
    (-1.5685, 0.2836, None),
    (-22.7897, 0.228, 1.68),
    (1.2335, 0.0461, None),
    (1.7701, 0.7835, 1.55),  # 10
    (-1.6265, 0.717, None),
    (0.5879, 0.2561, 1.55),
    (0.5338, 0.5916, None),
    (0.0, 0.21, 1.52),
    (0.0, 0.1745, None),  # 15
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
