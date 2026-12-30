"""Partly color corrected projection television lens, 74.9-75.3 mm, F/1.19-1.2, table 2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.1  # nm
STOP = 6
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d10, d14
    1: (769.89, 29.416, 0.0),
    2: (914.1, 28.715, 0.0),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, -1.5682e-06, -8.8872e-10, -4.0656e-13, 4.1805e-17, 1.7413e-19, -4.5166e-23),
    2: (0.0, -1.2788e-09, -3.0172e-12, -5.7082e-15, -6.9688e-18, -6.8894e-21, -4.5975e-24),
    3: (0.0, 5.5753e-08, 1.0686e-10, 1.6634e-13, 2.2197e-17, -3.0723e-20, -4.5797e-23),
    4: (0.0, -8.3683e-07, -9.8124e-10, 1.0071e-13, 1.2402e-16, 2.2547e-19, -1.2612e-22),
    9: (0.0, -1.8654e-07, -1.4606e-10, 3.302e-12, -4.3894e-15, 2.7316e-18, -5.1357e-22),
    10: (0.0, -1.7405e-07, 2.6987e-09, -5.4255e-12, 8.644e-15, -6.7446e-18, 2.2054e-21),
    11: (0.0, -7.2604e-06, 1.3847e-08, -3.01488e-11, 3.5523e-14, -2.1416e-17, 4.9592e-21),
}  # fmt: skip


def rows(d10, d14):
    """Surfaces 1 to 14: radius (0 is flat), thickness, index."""
    return [
        (68.3529, 5.0, 1.59495),  # 1
        (60.1983, 0.5, None),
        (66.1998, 13.0, 1.49354),
        (101.6611, 3.35577, None),
        (0.0, 5.0, None),  # 5
        (92.1515, 20.0, 1.64128),
        (-101.3913, 8.64185, None),
        (0.0, 0.1, None),
        (-188.4645, 10.0, 1.49354),
        (-83.2324, d10, None),  # 10
        (-48.8548, 4.0, 1.49354),
        (-45.0, 11.5, 1.4474),
        (0.0, 14.6, 1.563),
        (-350.0, d14, None),  # 14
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


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
lens = build(table, distance=distance)
out["magnification_1"] = magnification(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table)
out["f_2"] = focal_length(lens)
lens = build(table, distance=distance)
out["magnification_2"] = magnification(lens)
print(json.dumps(out))
