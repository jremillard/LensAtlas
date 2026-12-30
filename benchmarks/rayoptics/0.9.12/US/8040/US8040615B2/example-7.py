"""Zoom lens, 11 elements, 6.55 to 60.1 mm, f/3.5 to 3.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.33  # no value depends on it

POSITIONS = {  # d5, d11, d19, d22, d26
    1: (1.0202, 15.43955, 8.90776, 3.92934, 2.372215),
    2: (12.17258, 4.28717, 3.12446, 9.71264, 2.37254),
    3: (15.26467, 1.19508, 10.80427, 2.03283, 2.372829),
}

ASPHERES = {  # surface: K, A4, A6
    4: (-0.5, 3.3629e-06, 0.0),
    7: (-1.4928, 0.0012905, -1.7632e-05),
    13: (-0.3632, -0.00029697, 0.0),
    22: (-100.0, -0.00030121, 0.0),
}  # fmt: skip


def rows(d5, d11, d19, d22, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (23.8479, 1.4, 2.00069),  # 1
        (18.7624, 5.9, 1.433852),
        (167.907, 0.1, None),
        (16.8888, 5.3, 1.45457),
        (-5137.146, d5, None),  # 5
        (-46.5253, 1.0, 1.85135),
        (4.2808, 2.2, None),
        (21.5453, 1.0, 1.804),
        (10.8456, 0.6, None),
        (9.0254, 1.5, 1.94595),  # 10
        (20.1834, d11, None),
        (0.0, 0.3, None),
        (5.4471, 2.1, 1.51428),
        (20.0657, 0.9, None),
        (21.6048, 1.0, 1.83481),  # 15
        (6.2337, 0.4, None),
        (10.2439, 1.8, 1.456),
        (-9.5325, 0.0, None),
        (0.0, d19, None),
        (9.4629, 1.0, 2.00069),  # 20
        (6.5553, 2.6, 1.433852),
        (-46.2338, d22, None),
        (0.0, 0.9, 1.54437),
        (0.0, 0.5, None),
        (0.0, 0.5, 1.5168),  # 25
        (0.0, d26, None),  # 26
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
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
