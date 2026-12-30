"""Miniature camera lens, 6 elements, 4.569 mm, f/2.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.23  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-0.28592, 0.0051883, 0.00084534, -0.010723, 0.0052957, -0.010306, 0.0033319, -0.0049415),
    2: (10.672, -0.13809, 0.102, -0.032722, -0.034945, 0.0080205, 0.0067722, -0.0026136),
    3: (23.716, -0.15844, 0.17071, -0.05982, -0.023704, 0.0095151, 0.013357, -0.0033064),
    4: (5.4172, -0.046361, 0.080437, -0.025747, 0.015441, -0.033768, 0.044662, -0.01678),
    5: (0.0, -0.074401, -0.014146, -0.013275, -0.018401, 0.024606, -0.025697, 0.015551),
    6: (-6.3599, -0.070277, -0.019604, 0.0034523, 0.0025951, -0.013926, 0.0094235, -0.00096196),
    7: (-54.237, -0.12076, 0.071851, -0.014057, -0.00020996, 0.0024784, -0.0012793, 0.00016633),
    8: (1.0226, -0.12253, 0.060471, -0.00077593, -0.0020674, -0.0003181, 0.00011129, -3.0809e-06),
    9: (-2.1848, -0.06371, 0.0017843, -0.00048502, -0.00096903, 0.00059277, -0.00018946, 2.308e-05),
    10: (0.0, 0.032513, -0.032153, 0.0090373, -0.0015364, 0.00018029, -1.566e-05, 8.5424e-07),
    11: (-1.7421, 0.022194, -0.015711, 0.0058145, -0.00099072, 8.9603e-05, -4.2322e-06, 8.471e-08),
    12: (-23.14, 0.0044143, -0.0083799, 0.0026468, -0.0005116, 5.2776e-05, -2.6506e-06, 5.9948e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.713, 0.591, 1.5439),  # 1
    (7.372, 0.067, None),
    (6.793, 0.328, 1.6448),
    (3.234, 0.45, None),
    (-150.025, 0.513, 1.5439),  # 5
    (-6.838, 0.272, None),
    (-5.327, 0.355, 1.6355),
    (-9.325, 0.379, None),
    (2.866, 0.442, 1.5352),
    (-46.533, 0.828, None),  # 10
    (-1.39, 0.276, 1.713),
    (-5.898, 0.35, None),
    (0.0, 0.21, 1.5168),
    (0.0, 0.14, None),  # 14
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
