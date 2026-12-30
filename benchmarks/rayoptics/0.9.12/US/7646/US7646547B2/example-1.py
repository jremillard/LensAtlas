"""Zoom lens, 7 elements, 7.51 to 21.62 mm, f/3.8 to 6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 4
EPD = 0.38  # no value depends on it

POSITIONS = {  # d3, d9, d12
    1: (17.3, 2.97, 7.69),
    2: (7.83, 4.98, 12.51),
    3: (2.77, 4.93, 20.26),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 0.000225854, 1.86696e-05, -7.96203e-07, 1.00881e-08),
    2: (0.896, 0.000534315, -6.014e-05, 3.0615e-06, -5.43479e-08),
    3: (0.0, 0.000140815, 1.94199e-05, -8.79011e-07, 1.17235e-08),
    5: (-1.905, 0.0015079, 3.42444e-06, 4.39108e-07, -1.94935e-08),
    8: (1.307, 0.00256621, 8.98679e-05, 1.50168e-05, -9.32075e-07),
    10: (0.0, 0.000234287, 4.67565e-06, -1.46515e-07, -2.23974e-09),
}  # fmt: skip


def rows(d3, d9, d12):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (-13.266, 0.7, 1.90366),  # 1
        (10.64, 1.43, 1.94595),
        (120.518, d3, None),
        (0.0, -0.4, None),
        (5.323, 2.15, 1.8061),  # 5
        (11.829, 1.09, 1.84666),
        (4.228, 2.0, 1.58313),
        (8.8, 0.74, None),
        (0.0, d9, None),
        (31.396, 1.4, 1.618),  # 10
        (-16.128, 1.0, 1.94595),
        (-17.23, d12, None),
        (0.0, 0.5, 1.51633),
        (0.0, 0.5, None),
        (0.0, 0.5, 1.51633),  # 15
        (0.0, 0.42, None),  # 16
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
# From surface 12, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[11:-1])
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
# From surface 12, the last one with power, with the plates as thickness / index.
out["bf_2"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[11:-1])
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
# From surface 12, the last one with power, with the plates as thickness / index.
out["bf_3"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[11:-1])
print(json.dumps(out))
