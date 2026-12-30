"""Zoom lens, 11 elements, 4.42 to 132 mm, f/2.87 to 5.76. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.22  # no value depends on it

POSITIONS = {  # d5, d11, d12, d18, d20, d22, d24
    1: (0.78, 33.41, 10.41, 2.0, 4.72, 9.09, 0.488875),
    2: (6.57, 22.4, 5.12, 3.67, 5.84, 10.6, 0.49294),
    3: (30.23, 8.31, 3.39, 5.89, 4.59, 18.55, 0.491403),
    4: (56.61, 1.73, 1.35, 9.81, 17.0, 9.64, 0.476675),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (-0.0787705, -2.08842e-05, -6.77575e-08, 5.93737e-09, -3.42438e-10),
    13: (0.661411, -0.000147276, -9.84917e-07, -2.08424e-08, 0.0),
    14: (-10.0023, 6.40118e-05, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d11, d12, d18, d20, d22, d24):
    """Surfaces 1 to 24: radius (0 is flat), thickness, index."""
    return [
        (122.347, 1.6, 1.8061),  # 1
        (49.639, 4.89, 1.497),
        (-177.205, 0.18, None),
        (42.896, 3.0, 1.60311),
        (138.111, d5, None),  # 5
        (93.418, 1.0, 1.84862),
        (7.704, 5.02, None),
        (-30.312, 0.7, 1.7725),
        (36.11, 0.3, None),
        (18.112, 2.0, 1.94595),  # 10
        (95.392, d11, None),
        (0.0, d12, None),
        (10.384, 2.91, 1.58313),
        (-93.636, 3.16, None),
        (29.195, 0.7, 1.84666),  # 15
        (9.894, 0.45, None),
        (17.618, 1.81, 1.48749),
        (-19.844, d18, None),
        (367.114, 0.7, 1.48749),
        (22.067, d20, None),  # 20
        (17.549, 1.65, 1.48749),
        (-2151.908, d22, None),
        (0.0, 0.8, 1.51633),
        (0.0, d24, None),  # 24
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
