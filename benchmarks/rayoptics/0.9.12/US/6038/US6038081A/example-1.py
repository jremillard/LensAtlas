"""Video camera zoom lens, 13 elements, 4.16 to 56.49 mm, f/1.24 to 2.05. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11  # not given in the patent
EPD = 0.21  # no value depends on it

POSITIONS = {  # d5, d10, d14, d20, d22
    1: (0.5, 25.6, 5.08, 6.33, 2.007997),
    2: (14.94, 11.16, 2.06, 9.35, 2.011165),
    3: (22.78, 3.32, 5.02, 6.39, 2.035912),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (2.4687, -6.1883e-06, 3.4779e-08, -1.7132e-10, 4.2697e-13, -3.888e-16),
    3: (7.859, -3.105e-06, 7.122e-08, -4.364e-10, 1.4502e-12, -1.7492e-15),
    8: (-1.1613, 0.00023967, -1.3799e-05, -1.947e-08, 7.395e-08, -3.4722e-09),
    10: (-0.083891, 8.1537e-05, -5.9824e-06, 2.4032e-07, -6.9669e-09, 0.0),
    14: (-0.08902, 8.154e-06, 1.5104e-06, -2.4161e-08, 1.2701e-10, 0.0),
    15: (-1.312, 3.877e-06, 2.5109e-06, -1.0716e-08, -5.8623e-10, 7.305e-12),
    17: (1.5596, 0.00012411, -3.7295e-06, 3.472e-07, -1.0124e-08, 1.0318e-10),
}  # fmt: skip


def rows(d5, d10, d14, d20, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (56.516, 10.6, 1.541),  # 1
        (-28.352, 2.0, 1.583),
        (89.82, 0.2, None),
        (27.897, 4.9, 1.6968),
        (-326.707, d5, None),  # 5
        (67.765, 0.55, 1.816),
        (5.583, 3.5, None),
        (-9.349, 1.65, 1.497),
        (7.664, 3.1, 1.583),
        (-31.321, d10, None),  # 10
        (17.459, 3.5, 1.51823),
        (-96.837, 0.8, None),
        (-30.0, 1.5, 1.583),
        (-32.443, d14, None),
        (16.522, 4.6, 1.497),  # 15
        (-19.99, 1.8, 1.583),
        (30.139, 0.5, None),
        (18.857, 0.6, 1.84666),
        (10.55, 3.85, 1.6968),
        (-29.102, d20, None),  # 20
        (0.0, 4.48, 1.51633),
        (0.0, d22, None),  # 22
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
