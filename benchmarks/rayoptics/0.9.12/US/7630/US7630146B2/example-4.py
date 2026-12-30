"""Zoom lens, 5 elements, 7.51 to 21.62 mm, f/3.7 to 6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 4
EPD = 0.38  # no value depends on it

POSITIONS = {  # d3, d9
    1: (16.35, 8.37),
    2: (5.91, 11.76),
    3: (1.0, 16.35),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -0.000620263, 8.15585e-05, -2.45369e-06, 2.5075e-08),
    2: (0.0, 0.000300523, 2.75079e-05, -9.01268e-07, 0.0),
    3: (0.0, -0.000950787, 0.000134775, -4.43015e-06, 5.17908e-08),
    5: (-7.363, 0.00376149, -6.88591e-05, -2.20188e-05, 2.9473e-06),
    8: (-100.0, 0.00318713, 0.000399294, -0.000102805, 1.15388e-05),
}  # fmt: skip


def rows(d3, d9):
    """Surfaces 1 to 13: radius (0 is flat), thickness, index."""
    return [
        (-18.68, 0.7, 1.755),  # 1
        (15.104, 1.0, 1.63494),
        (82.143, d3, None),
        (0.0, -0.4, None),
        (6.141, 2.0, 1.8061),  # 5
        (-7.921, 0.7, 1.84666),
        (22.631, 2.1, 1.497),
        (22.47, 0.74, None),
        (0.0, d9, None),
        (0.0, 0.5, 1.51633),  # 10
        (0.0, 0.5, None),
        (0.0, 0.5, 1.51633),
        (0.0, 0.42, None),  # 13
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
# From surface 8, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[7:-1])
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
# From surface 8, the last one with power, with the plates as thickness / index.
out["bf_2"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[7:-1])
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
# From surface 8, the last one with power, with the plates as thickness / index.
out["bf_3"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[7:-1])
print(json.dumps(out))
