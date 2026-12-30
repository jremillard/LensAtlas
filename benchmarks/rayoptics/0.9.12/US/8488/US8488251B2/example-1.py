"""Zoom lens, 11 elements, 5.09 to 69.01 mm, f/3.4 to 6.21. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.25  # no value depends on it

POSITIONS = {  # d5, d11, d19, d22
    1: (0.85, 20.7, 5.17, 4.64),
    2: (3.93, 14.18, 4.83, 7.02),
    3: (24.38, 2.02, 8.62, 12.62),
    4: (27.26, 2.0, 22.57, 3.03),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (-0.0294966, -0.000256243, -3.86058e-06, 5.95265e-07, -2.52991e-08),
    14: (-21.4324, 0.000147358, 1.04081e-05, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d11, d19, d22):
    """Surfaces 1 to 24: radius (0 is flat), thickness, index."""
    return [
        (44.91, 1.1, 1.80518),  # 1
        (26.922, 3.02, 1.497),
        (213.269, 0.2, None),
        (29.723, 2.42, 1.6968),
        (142.326, d5, None),  # 5
        (597.524, 0.8, 1.883),
        (6.989, 2.95, None),
        (-19.693, 0.65, 1.713),
        (27.817, 1.1, None),
        (17.283, 1.26, 1.94595),  # 10
        (100.561, d11, None),
        (0.0, 1.97, None),
        (5.868, 2.6, 1.55332),
        (-22.271, 1.98, None),
        (112.968, 0.7, 1.90366),  # 15
        (4.627, 0.23, None),
        (5.315, 2.2, 1.58144),
        (-599.875, 0.6, None),
        (0.0, d19, None),
        (19.791, 2.12, 1.804),  # 20
        (-29.812, 0.7, 1.84666),
        (113.196, d22, None),
        (0.0, 0.8, 1.49831),
        (0.0, 1.0, None),  # 24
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
# From surface 22, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[21:-1])
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
# From surface 22, the last one with power, with the plates as thickness / index.
out["bf_2"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[21:-1])
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
# From surface 22, the last one with power, with the plates as thickness / index.
out["bf_3"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[21:-1])
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
# From surface 22, the last one with power, with the plates as thickness / index.
out["bf_4"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[21:-1])
print(json.dumps(out))
