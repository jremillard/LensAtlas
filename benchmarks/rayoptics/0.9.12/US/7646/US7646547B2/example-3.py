"""Zoom lens, 6 elements, 7.51 to 21.62 mm, f/3.82 to 6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 4
EPD = 0.38  # no value depends on it

POSITIONS = {  # d3, d9, d11
    1: (17.61, 2.97, 8.27),
    2: (7.9, 5.53, 12.95),
    3: (2.54, 5.19, 20.59),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 9.96784e-05, 1.88177e-05, -6.94583e-07, 8.21071e-09),
    2: (1.014, 0.000362106, -3.16045e-05, 8.37338e-07, -5.03458e-09),
    3: (0.0, 3.52517e-05, 1.98363e-05, -8.69684e-07, 1.24506e-08),
    5: (-1.669, 0.00163669, 1.85525e-05, -5.86746e-07, 4.17552e-08),
    8: (0.817, 0.00229412, 0.000147421, 1.37442e-06, 2.88869e-07),
    10: (0.0, 0.000155155, 1.10296e-05, -1.02387e-06, 3.11979e-08),
}  # fmt: skip


def rows(d3, d9, d11):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (-14.202, 0.7, 1.90366),  # 1
        (11.602, 2.06, 1.94595),
        (100.0, d3, None),
        (0.0, -0.4, None),
        (4.895, 2.0, 1.8061),  # 5
        (6.312, 0.7, 1.84666),
        (3.493, 2.0, 1.58313),
        (7.286, 0.74, None),
        (0.0, d9, None),
        (16.641, 1.44, 1.497),  # 10
        (-17.351, d11, None),
        (0.0, 0.5, 1.51633),
        (0.0, 0.5, None),
        (0.0, 0.5, 1.51633),
        (0.0, 0.42, None),  # 15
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
