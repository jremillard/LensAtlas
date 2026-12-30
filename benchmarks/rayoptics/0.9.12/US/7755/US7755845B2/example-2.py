"""Zoom lens, 11 elements, 3.5 to 136.15 mm, f/1.67 to 5.38. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 0.17  # no value depends on it

POSITIONS = {  # d7, d12, d15, d20, d26
    1: (0.6, 32.37, 9.62, 8.42, 1.354234),
    2: (24.3, 8.67, 4.99, 13.05, 1.368661),
    3: (30.52, 2.44, 18.52, 0.5, 1.321563),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    14: (1.886, -9.412e-05, -1.924e-06, 0.0, 0.0),
    15: (0.0, -4.069e-05, -1.588e-06, -1.767e-09, 0.0),
    16: (-1.127, -1.92e-06, -1.776e-07, -5.067e-09, 5.419e-11),
    17: (0.0, 9.379e-05, -4.655e-07, 0.0, 0.0),
}  # fmt: skip


def rows(d7, d12, d15, d20, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (50.493, 1.65, 1.84666),  # 1
        (30.309, 5.42, 1.51633),
        (294.807, 0.2, None),
        (31.866, 3.5, 1.48749),
        (126.658, 0.2, None),  # 5
        (37.603, 2.73, 1.696797),
        (62.948, d7, None),
        (76.728, 0.7, 2.0033),
        (6.529, 3.47, None),
        (-22.254, 0.6, 1.669979),  # 10
        (7.455, 2.13, 1.92286),
        (68.866, d12, None),
        (0.0, 1.11, None),
        (23.853, 1.97, 1.583126),
        (-500.0, d15, None),  # 15
        (20.088, 2.9, 1.583126),
        (-49.325, 0.35, None),
        (475.741, 0.65, 1.92286),
        (21.567, 3.34, 1.603112),
        (-17.6, d20, None),  # 20
        (0.0, 0.3, 1.514),
        (0.0, 1.51, None),
        (0.0, 1.78, 1.544),
        (0.0, 0.6, None),
        (0.0, 0.75, 1.49),  # 25
        (0.0, d26, None),  # 26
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
# From surface 20, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[19:-1])
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
# From surface 20, the last one with power, with the plates as thickness / index.
out["bf_2"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[19:-1])
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
# From surface 20, the last one with power, with the plates as thickness / index.
out["bf_3"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[19:-1])
print(json.dumps(out))
