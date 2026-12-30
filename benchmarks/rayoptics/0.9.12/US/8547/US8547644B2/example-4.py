"""Zoom lens, 11 elements, 18.2 to 43.61 mm, f/3.13 to 5.76. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 0.91  # no value depends on it

POSITIONS = {  # d4, d14, d16, d20
    1: (13.81, 1.93, 2.0, 3.39),
    2: (4.33, 2.69, 2.0, 10.15),
    3: (1.6, 2.45, 1.99, 17.91),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 3.93995e-06, 5.19865e-09, -5.76208e-11, 1.30768e-12),
    5: (0.0, -3.90943e-05, 5.14878e-08, -3.2717e-09, 2.02039e-11),
    11: (0.0, -0.000133975, -2.84731e-07, -1.25955e-08, 3.31385e-10),
    18: (0.0, -2.77017e-05, -6.65061e-07, 1.21342e-08, -1.84742e-10),
}  # fmt: skip


def rows(d4, d14, d16, d20):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (-93.313, 1.8, 1.7725),  # 1
        (14.785, 4.34, None),
        (21.599, 2.46, 2.0196),
        (34.169, d4, None),
        (18.788, 3.63, 1.59201),  # 5
        (-35.901, 0.1, None),
        (23.208, 1.93, 1.55332),
        (-90.367, 0.8, 1.84666),
        (96.686, 2.19, None),
        (0.0, 2.0, None),  # 10
        (-29.399, 1.4, 1.73077),
        (14.505, 0.0, None),
        (14.638, 3.03, 1.55332),
        (-10.885, d14, None),
        (-67.89, 1.5, 1.51633),  # 15
        (217.261, d16, None),
        (-27.159, 2.36, 1.80486),
        (-15.0, 3.46, None),
        (-9.147, 1.2, 1.804),
        (-109.089, d20, None),  # 20
        (-88.284, 3.2, 1.883),
        (-28.458, 0.1, None),
        (0.0, 2.36, 1.5168),
        (0.0, 1.1, None),
        (0.0, 0.5, 1.5168),  # 25
        (0.0, 0.57, None),  # 26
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
