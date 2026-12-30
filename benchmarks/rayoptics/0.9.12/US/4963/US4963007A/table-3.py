"""Projection television lens fully corrected for color, 7 lenses, f = 140.2 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d10, d14
    1: (19.81, 4.16),
    2: (17.44, 3.0),
    3: (22.71, 5.99),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (1.3258, -1.1621e-07, -4.9544e-11, 1.8681e-14, -6.7047e-18, 1.1303e-21, -6.9308e-26),
    2: (0.0, 3.806e-09, -6.2373e-12, -2.5648e-15, 2.7436e-18, -5.4489e-22, 6.9514e-26),
    3: (0.0, -3.2858e-08, -4.796e-12, -1.6998e-16, 2.1168e-19, 1.9367e-23, -7.8372e-27),
    4: (0.0, 3.2858e-08, 4.796e-12, 1.6998e-16, -2.1168e-19, -1.9367e-23, 7.8372e-27),
    9: (0.0, -1.8988e-07, 7.9851e-11, -2.8921e-14, 5.4158e-18, -5.061e-22, -7.2986e-28),
    10: (0.0, 1.1973e-07, 1.5072e-10, -2.3489e-14, 8.1292e-18, 2.3668e-21, -5.5905e-25),
    11: (0.0, 5.1476e-08, 1.3917e-11, -2.1354e-14, 9.6526e-19, 2.4004e-21, -8.5472e-25),
    12: (0.0, 3.0763e-07, -8.2701e-11, -7.9401e-15, 4.0372e-18, -5.5063e-23, -1.1513e-24),
    13: (0.0, 1.6025e-07, -3.3837e-10, 8.2317e-14, 3.3406e-17, -1.6682e-20, 2.3173e-25),
    14: (0.0, -4.7193e-07, -7.7318e-11, 2.9802e-14, -5.7967e-18, 2.5949e-22, -4.0005e-26),
}  # fmt: skip


def rows(d10, d14):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (118.0413, 19.0, 1.49354),  # 1
        (279.5864, 20.102, None),
        (-270.8739, 9.0, 1.59495),
        (270.8739, 14.9593, None),
        (171.0173, 40.5796, 1.51872),  # 5
        (-171.0173, 0.2, None),
        (83.7713, 35.633, 1.51872),
        (-1328.341, 9.975, None),
        (2057.521, 8.0, 1.59495),
        (85.7104, d10, None),  # 10
        (257.6417, 19.0, 1.49354),
        (-178.9754, 25.2767, None),
        (-69.6645, 5.0, 1.49354),
        (466.9425, d14, None),
        (0.0, 6.5, 1.537),  # 15
        (0.0, 4.81, 1.42),
        (0.0, 5.75, 1.572),
        (0.0, 0.0024, None),  # 18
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
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
