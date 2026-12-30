"""Wide-angle lens, 7 elements, 2.208 mm, f/2.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.11  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (0.0, 0.31002, -0.29503, 0.28317, -0.20299, 0.10617, -0.038477, 0.0089235, -0.0010171, 0.0),
    2: (0.0, 0.47195, -0.73024, 4.304, -20.176, 61.045, -111.29, 118.47, -66.383, 14.613),
    4: (0.0, -0.22917, 3.0147, -40.832, 317.59, -1557.6, 4843.9, -9259.8, 9906.2, -4533.9),
    5: (0.0, 0.22146, -1.3293, -1.1163, 23.486, -87.878, 171.61, -190.34, 112.92, -27.833),
    6: (0.0, 0.44416, -2.2998, 6.8026, -13.77, 18.629, -16.718, 9.1499, -2.7899, 0.36154),
    7: (3.5223, 0.061073, 0.031613, -0.22312, -0.35366, 1.303, -1.5539, 1.0212, -0.37599, 0.060364),
    8: (0.0, -0.018678, -0.69474, 1.5054, -1.4444, -0.041465, 1.3557, -1.216, 0.44998, -0.062605),
    9: (0.0, 0.17011, -1.3565, 2.886, -3.5697, 2.8343, -1.4554, 0.46559, -0.084193, 0.0065602),
    10: (0.0, 0.31398, -0.57234, 0.58151, -0.56608, 0.54464, -0.38429, 0.16416, -0.037321, 0.0034531),
    11: (-10.721, -0.072996, 0.38193, -0.59229, 0.27739, 0.092762, -0.15303, 0.066167, -0.012843, 0.0009566),
    12: (0.0, 0.077374, -0.028223, -0.1338, 0.024273, 0.074304, -0.052579, 0.015103, -0.0020312, 0.00010372),
    13: (0.0, 0.13199, -0.29886, 0.17046, -0.049096, 0.0077268, -0.00057182, -5.5657e-06, 4.1023e-06, -2.2104e-07),
    14: (-4.959, -0.052442, -0.34439, 0.38477, -0.19652, 0.057803, -0.010559, 0.0011784, -7.3834e-05, 1.9926e-06),
    15: (-2.3757, -0.32066, 0.18674, -0.068573, 0.017729, -0.0033963, 0.0004661, -4.217e-05, 2.2082e-06, -5.0026e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-5.0513, 0.4, 1.5438),  # 1
    (4.65973, 0.627, None),
    (0.0, 0.147, None),
    (116.04444, 0.597, 1.5438),
    (-1.9373, 0.03, None),  # 5
    (38.05255, 0.886, 1.5438),
    (-2.79445, 0.03, None),
    (3.28115, 0.26, 1.67),
    (2.04173, 0.269, None),
    (14.2609, 0.92, 1.5438),  # 10
    (-1.65814, 0.05, None),
    (18.16675, 0.38, 1.67),
    (3.08678, 0.097, None),
    (1.36099, 0.38, 1.661),
    (0.90828, 0.6, None),  # 15
    (0.0, 0.21, 1.5168),
    (0.0, 0.217, None),  # 17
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
