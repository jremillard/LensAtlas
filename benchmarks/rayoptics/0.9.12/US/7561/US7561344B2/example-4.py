"""Zoom lens, 8 elements, 6.78 to 32.36 mm, f/3.28 to 5.71. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.34  # no value depends on it

POSITIONS = {  # d3, d7, d12, d14, d16
    1: (1.8, 15.15, 5.19, 1.45, 2.809881),
    2: (4.99, 5.81, 9.2, 2.84, 2.815671),
    3: (15.16, 1.41, 15.64, 1.08, 2.818288),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, 0.000248921, -1.97347e-06, 0.0, 0.0),
    5: (-2.86375, 0.00185358, -2.41558e-05, 8.96295e-07, -1.58748e-08),
    8: (-2.3366, 0.000130026, 1.26205e-05, -1.57731e-06, 0.0),
}  # fmt: skip


def rows(d3, d7, d12, d14, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (24.751, 0.9, 1.84666),  # 1
        (15.33, 3.3, 1.772499),
        (135.311, d3, None),
        (-57.014, 1.3, 1.86153),
        (5.643, 2.16, None),  # 5
        (9.619, 1.7, 1.92286),
        (20.484, d7, None),
        (7.587, 2.2, 1.51948),
        (-15.058, 0.32, None),
        (6.462, 1.6, 1.772499),  # 10
        (15.488, 1.1, 1.84666),
        (4.018, d12, None),
        (9.638, 2.1, 1.48749),
        (-225.919, d14, None),
        (0.0, 0.3, 1.51633),  # 15
        (0.0, d16, None),  # 16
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
# From surface 14, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[13:-1])
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
# From surface 14, the last one with power, with the plates as thickness / index.
out["bf_2"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[13:-1])
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
# From surface 14, the last one with power, with the plates as thickness / index.
out["bf_3"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[13:-1])
print(json.dumps(out))
