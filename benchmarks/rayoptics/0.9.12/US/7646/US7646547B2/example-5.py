"""Zoom lens, 7 elements, 7.51 to 21.62 mm, f/3.83 to 6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 4
EPD = 0.38  # no value depends on it

POSITIONS = {  # d3, d9, d12
    1: (18.05, 3.07, 7.12),
    2: (8.08, 5.81, 11.34),
    3: (2.53, 5.1, 18.6),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 8.38894e-05, 2.14564e-05, -7.37668e-07, 8.0174e-09),
    2: (1.549, 0.000321241, -2.09401e-05, 4.65732e-07, -1.99254e-09),
    3: (0.0, 3.14284e-05, 2.28984e-05, -8.8593e-07, 1.09228e-08),
    5: (-1.745, 0.00162305, 1.37282e-05, -4.14769e-07, 3.67154e-08),
    8: (1.277, 0.002481, 0.000174672, -3.77235e-06, 1.25351e-06),
    10: (0.0, 0.000159776, 1.39303e-05, -1.32488e-06, 4.37187e-08),
}  # fmt: skip


def rows(d3, d9, d12):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (-14.496, 0.7, 1.90366),  # 1
        (11.651, 1.6, 1.94595),
        (120.518, d3, None),
        (0.0, -0.4, None),
        (5.011, 2.0, 1.8061),  # 5
        (9.861, 0.9, 1.84666),
        (3.994, 2.0, 1.58313),
        (7.362, 0.64, None),
        (0.0, d9, None),
        (14.0, 1.4, 1.497),  # 10
        (-25.543, 1.0, 1.94595),
        (-24.847, d12, None),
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
