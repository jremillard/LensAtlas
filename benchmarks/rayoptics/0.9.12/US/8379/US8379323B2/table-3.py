"""Miniature camera lens, 6 elements, 4.43 mm, f/2.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.22  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    2: (-0.476032, 0.0254298, 0.0153804, -0.00248347, 0.0290237, -0.0265496, -0.000730649, 0.0),
    3: (-1.0, 0.0252926, 0.0154688, 0.0199049, -0.122054, 0.087586, -0.0386728, 0.0),
    4: (-5.91073, -0.0487798, 0.186193, -0.26735, 0.131544, -0.0852223, 0.0462734, 0.0),
    5: (-1.0, -0.0808942, 0.253211, -0.206546, 0.0388097, 0.0408564, 0.0113271, 0.0),
    6: (2.57359, -0.160529, 0.182655, -0.155708, 0.158151, -0.0594267, -0.00556091, 0.0),
    7: (-1.0, -0.14627, 0.183422, -0.113756, 0.0820728, -0.0128951, -0.00752201, 0.0),
    8: (-1.0, -0.0532578, 0.120477, -0.0115296, -0.0354851, 0.00598271, 0.00241084, 0.0),
    9: (-2.61686, 0.00358071, 0.0201348, -0.00550689, 0.000377441, 0.00082615, 0.0, 0.0),
    10: (2.18581, -0.026547, -0.0123894, 0.00828562, 0.00139913, 2.67068e-05, -0.000162008, 0.0),
    11: (-0.589386, 0.039602, -0.0157285, 0.0314502, -0.0116594, 0.0012062, 1.94351e-05, 0.0),
    12: (-1.84217, 0.0651573, -0.0325092, 0.0087574, -0.000648225, 3.90634e-05, -1.17214e-05, -2.85019e-06),
    13: (-1.0, 0.032786, -0.0203748, 0.0029499, -6.37162e-06, -4.25862e-05, -2.83942e-06, 9.2894e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.265, None),  # 1
    (1.49021, 0.577, 1.53),
    (-12.4368, 0.164, None),
    (-7.9773, 0.264, 1.634),
    (2.64362, 0.313, None),  # 5
    (5.5556, 0.385, 1.583),
    (-8.3333, 0.264, None),
    (-2.39314, 0.353, 1.544),
    (-2.41349, 0.256, None),
    (-4.4963, 0.5, 1.53),  # 10
    (-1.70029, 0.49, None),
    (-1.09672, 0.365, 1.53),
    (-7.5758, 0.4, None),
    (0.0, 0.3, 1.517),
    (0.0, 0.289, None),  # 15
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
