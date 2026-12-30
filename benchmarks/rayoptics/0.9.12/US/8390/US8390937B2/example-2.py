"""Zoom lens, 9 elements, 7.004 to 32.883 mm, f/3.65 to 5.82. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 0.35  # no value depends on it

POSITIONS = {  # d3, d9, d16, d18, d22
    1: (1.2, 17.52768, 4.71823, 3.71992, 0.616824),
    2: (7.06161, 8.65222, 6.52061, 5.21992, 0.599752),
    3: (12.15828, 2.0092, 15.48467, 4.21992, 0.582564),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (-3.3094, 0.0014873, -2.1007e-05, 6.4445e-07, -5.1019e-09),
    11: (-0.5221, -0.00020348, 7.5613e-06, -1.4914e-06, 9.9058e-08),
    17: (3.6827, -0.00046916, -1.8056e-05, 8.2481e-07, -5.3667e-08),
}  # fmt: skip


def rows(d3, d9, d16, d18, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (19.1719, 0.9, 1.92286),  # 1
        (15.1685, 3.6, 1.64),
        (273.417, d3, None),
        (149.2271, 1.0, 1.8061),
        (6.5113, 2.7, None),  # 5
        (-31.6335, 0.8, 1.754998),
        (22.9924, 0.2, None),
        (12.5695, 1.9, 1.808095),
        (308.9382, d9, None),
        (0.0, 1.5, None),  # 10
        (9.5464, 1.8619, 1.58913),
        (-19.6098, 0.2, None),
        (6.596, 2.6, 1.496999),
        (16.0145, 1.0, 1.805181),
        (4.7467, 1.0, None),  # 15
        (0.0, d16, None),
        (10.6932, 1.7, 1.51633),
        (66.4488, d18, None),
        (0.0, 0.553, 1.54437),
        (0.0, 0.513, None),  # 20
        (0.0, 0.5, 1.51633),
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
