"""Zoom lens, 7 elements, 28.5 to 118 mm, f/5.6 to 12.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d8, d12
    1: (2.9, 11.62, 7.99985),
    2: (2.9, 8.96, 14.296844),
    3: (0.25, 4.99, 41.272395),
    4: (0.25, 2.82, 71.794572),
    5: (0.25, 2.34, 83.193898),
}

ASPHERES = {  # surface: K, A4, A6, A8
    8: (0.0, 7.0277e-05, -5.1341e-08, -1.0357e-09),
    9: (0.0, 9.6011e-05, 1.092e-06, 1.044e-09),
    10: (0.0, 2.5227e-05, 1.3145e-06, 0.0),
}  # fmt: skip


def rows(d3, d8, d12):
    """Surfaces 1 to 12: radius (0 is flat), thickness, index."""
    return [
        (-18.55, 1.2, 1.78117),  # 1
        (76.577, 1.99, 1.7856),
        (-76.577, d3, None),
        (16.66, 5.65, 1.48849),
        (-10.445, 1.5, 1.801),  # 5
        (-78.741, 0.18, None),
        (47.914, 2.8, 1.7275),
        (-17.212, d8, None),
        (-114.327, 2.69, 1.58547),
        (-27.961, 4.14, None),  # 10
        (-10.298, 1.4, 1.78685),
        (-135.093, d12, None),  # 12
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
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
out["bf_4"] = focus(lens)
table = rows(*POSITIONS[5])
lens = build(table)
out["f_5"] = focal_length(lens)
out["bf_5"] = focus(lens)
print(json.dumps(out))
