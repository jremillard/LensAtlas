"""Zoom lens, 7 elements, 3.333 to 7.7859 mm, f/2.8 to 3.9352. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.17  # no value depends on it

POSITIONS = {  # d6, d12, d14, d18
    1: (7.29784, 3.14566, 1.00104, 0.5),
    2: (4.16653, 5.54896, 1.72905, 0.5),
    3: (0.85, 3.56699, 7.02754, 0.5),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 0.0011766, -4.8617e-06, -3.3372e-07, 1.2244e-08),
    4: (0.0, -0.0010748, 7.6963e-05, 8.2193e-06, 0.0),
    6: (0.0, 0.00015654, 3.2747e-05, 1.9473e-06, 0.0),
    8: (0.0, 0.00018044, -1.7714e-05, 3.8209e-06, 0.0),
    10: (0.0, -0.0026367, -0.00018042, -4.7846e-05, 0.0),
    12: (0.0, 0.0020298, -0.00019021, -1.3554e-05, 0.0),
    14: (0.0, -0.00041699, -1.0364e-05, -3.3037e-09, 0.0),
}  # fmt: skip


def rows(d6, d12, d14, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (-8.74, 3.5, 1.8061),  # 1
        (0.0, 3.5, 1.8061),
        (0.0, 0.85, None),
        (-4.36, 0.7, 1.4875),
        (8.18, 1.05, 1.7552),  # 5
        (-120.52, d6, None),
        (0.0, 0.0, None),
        (3.93, 1.24, 1.4875),
        (153.51, 1.39, None),
        (5.74, 1.35, 1.6204),  # 10
        (-4.54, 0.7, 1.6477),
        (5.83, d12, None),
        (13.19, 2.55, 1.4875),
        (-17.08, d14, None),
        (0.0, 1.44, 1.5477),  # 15
        (0.0, 0.2, None),
        (0.0, 0.6, 1.5163),
        (0.0, d18, None),  # 18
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
