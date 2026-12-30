"""Zoom lens, 6 elements, 7.51 to 21.62 mm, f/3.53 to 6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 4
EPD = 0.38  # no value depends on it

POSITIONS = {  # d3, d9, d11
    1: (15.14, 3.07, 3.0),
    2: (5.98, 4.3, 5.35),
    3: (1.49, 4.0, 10.14),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 0.000222078, 8.37534e-06, -8.16149e-07, 1.31562e-08),
    2: (1.014, 0.00239436, 4.09562e-05, -2.46113e-06, -1.60636e-08),
    3: (0.0, -0.000789414, 2.0641e-05, -1.32623e-06, 3.81678e-08),
    5: (-1.43, 0.0018063, 4.88714e-05, -1.54594e-06, 1.1146e-07),
    8: (6.388, 0.0039446, 0.000566061, -4.60055e-05, 1.75053e-05),
    10: (0.0, -9.15114e-06, 6.05375e-05, 1.79123e-05, -4.84755e-07),
    11: (0.0, -0.000632528, -9.76173e-06, 1.82808e-05, 2.04038e-07),
}  # fmt: skip


def rows(d3, d9, d11):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (-23.713, 0.7, 1.90366),  # 1
        (18.969, 1.54, 1.63494),
        (100.0, d3, None),
        (0.0, -0.4, None),
        (4.385, 2.18, 1.8061),  # 5
        (5.648, 0.73, 1.84666),
        (3.45, 2.13, 1.58313),
        (8.777, 0.64, None),
        (0.0, d9, None),
        (9.572, 1.4, 1.497),  # 10
        (12.809, d11, None),
        (0.0, 0.5, 1.51633),
        (0.0, 0.5, None),
        (0.0, 0.5, 1.51633),
        (0.0, 0.41, None),  # 15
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
# From surface 11, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[10:-1])
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
# From surface 11, the last one with power, with the plates as thickness / index.
out["bf_2"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[10:-1])
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
# From surface 11, the last one with power, with the plates as thickness / index.
out["bf_3"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[10:-1])
print(json.dumps(out))
