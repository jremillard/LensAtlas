"""Zoom lens, 9 elements, 4.8 to 23.06 mm, f/3.4 to 6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.24  # no value depends on it

POSITIONS = {  # d4, d12, d16
    1: (14.79, 1.04, 3.72),
    2: (5.23, 7.19, 3.31),
    3: (0.6, 19.57, 3.2),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 0.000230462, -2.32974e-06, -4.19826e-10, 0.0),
    2: (-1.139, 0.000353617, 5.77702e-06, -2.02136e-07, 0.0),
    6: (0.0, 5.42425e-07, 3.28207e-05, 1.17839e-06, 0.0),
    8: (0.0, 0.000921096, 0.000124749, 5.68482e-06, 0.0),
    11: (0.0, 0.000571317, -0.00015456, 1.62938e-05, 0.0),
    13: (0.0, -0.000104005, 4.87637e-06, 8.2671e-07, -6.64788e-08),
    16: (0.0, 0.00015, -3e-06, 0.0, 0.0),
    17: (0.0, -0.000695258, -0.000167444, 4.54491e-06, 0.0),
    18: (0.0, -5.77585e-05, -0.000178396, 1.08789e-05, -2.68616e-07),
}  # fmt: skip


def rows(d4, d12, d16):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (-35.337, 0.85, 1.85135),  # 1
        (6.306, 1.5, None),
        (10.904, 1.8, 2.5),
        (18.125, d4, None),
        (0.0, 0.0, None),  # 5
        (5.116, 1.5, 1.85135),
        (11.394, 0.8, 1.902),
        (7.4, 0.3, None),
        (7.61, 1.07, 2.00069),
        (3.9, 1.8, 1.497),  # 10
        (-15.198, 0.5, None),
        (0.0, d12, None),
        (-13.012, 0.8, 1.85),
        (32.137, 0.48, None),
        (12.977, 2.42, 1.8044),  # 15
        (-10.107, d16, None),
        (-7.0, 0.85, 1.497),
        (-21.162, 0.1, None),
        (0.0, 0.5, 1.51633),
        (0.0, 0.5, None),  # 20
        (0.0, 0.5, 1.51633),
        (0.0, 0.37, None),  # 22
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
# From surface 18, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[17:-1])
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
# From surface 18, the last one with power, with the plates as thickness / index.
out["bf_2"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[17:-1])
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
# From surface 18, the last one with power, with the plates as thickness / index.
out["bf_3"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[17:-1])
print(json.dumps(out))
