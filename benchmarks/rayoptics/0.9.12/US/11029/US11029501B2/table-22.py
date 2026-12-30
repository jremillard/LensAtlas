"""Camera lens, 7 elements, f/1.83. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 0.2  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-0.1675, -0.00026924, 0.023538, -0.091561, 0.1725, -0.17724, 0.059275, 0.042443, -0.046119, 0.011788),
    2: (-18.9672, -0.059832, -0.053346, 0.50247, -1.6029, 2.9824, -3.4314, 2.3725, -0.90107, 0.14411),
    3: (-18.6399, -0.12687, 0.13952, -0.15064, 0.6388, -1.5929, 2.1472, -1.579, 0.57943, -0.074494),
    4: (-2.33, -0.047959, -0.15015, 2.0399, -9.8116, 29.47, -55.661, 64.059, -40.999, 11.211),
    5: (-20.7558, 0.022387, -0.061593, -0.073586, 0.14619, -0.085956, -0.39472, 0.92848, -0.91225, 0.40034),
    6: (-99.0, -0.024768, 0.081096, -0.94703, 4.151, -12.01, 21.711, -23.74, 14.33, -3.6156),
    7: (99.0, -0.19208, 0.17248, -0.70573, 2.2699, -5.8586, 10.269, -11.283, 6.9697, -1.7999),
    8: (-99.0, -0.20784, 0.032467, 0.41429, -2.0952, 4.9244, -6.977, 6.005, -2.8855, 0.59857),
    9: (-92.2254, -0.1526, 0.0092261, 0.18748, -0.38625, 0.37583, -0.27475, 0.1768, -0.087842, 0.021089),
    10: (-80.1729, -0.11501, -0.096273, 0.27807, -0.31465, 0.21157, -0.093141, 0.025998, -0.0037703, 0.00015132),
    11: (14.3463, 0.11522, -0.19703, 0.019607, 0.20622, -0.35859, 0.3058, -0.14551, 0.037077, -0.003983),
    12: (-25.1831, 0.18518, -0.065478, -0.039937, 0.028295, 0.0044322, -0.0091505, 0.0033577, -0.00053362, 3.2427e-05),
    13: (99.0, -0.13328, 0.050363, 0.046496, -0.042917, 0.014792, -0.0027335, 0.00028761, -1.6315e-05, 3.8904e-07),
    14: (-7.3552, -0.092011, 0.041673, -0.010094, -0.00084478, 0.0012182, -0.00032699, 4.2417e-05, -2.7586e-06, 7.2048e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.5946, 0.6255, 1.55),  # 1
    (5.711, 0.1134, None),
    (4.6745, 0.23, 1.67),
    (2.5782, 0.196, None),
    (4.5293, 0.228, 1.54),  # 5
    (14.3036, 0.1914, None),
    (-89.6703, 0.1692, 1.55),
    (64.996, 0.25, None),
    (11.4336, 0.34, 1.67),
    (8.1181, 0.2793, None),  # 10
    (6.9806, 0.5, 1.55),
    (-2.6606, 0.146, None),
    (55.5072, 0.56, 1.54),
    (1.3011, 0.2649, None),
    (0.0, 0.3164, 1.52),  # 15
    (0.0, 0.35, None),  # 16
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
lens = build(ROWS)
out["bf"] = focus(lens)
out["f"] = focal_length(lens)
print(json.dumps(out))
