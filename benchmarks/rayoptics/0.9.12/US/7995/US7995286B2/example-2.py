"""Zoom lens, 11 elements, 5.13 to 58.52 mm, f/3.6 to 5.78. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.26  # no value depends on it

POSITIONS = {  # d5, d11, d19, d22
    1: (0.8, 15.63, 5.42, 5.36),
    2: (3.01, 8.56, 6.85, 8.12),
    3: (14.28, 3.33, 10.4, 11.2),
    4: (23.12, 0.6, 19.06, 4.77),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 0.0, 0.0, -5.39028e-08, 8.28382e-10),
    7: (-1.93021, 0.00179188, 8.34873e-07, 7.24157e-08, 0.0),
    13: (-3.77479, 0.000158413, 4.53171e-07, -2.49737e-07, 0.0),
}  # fmt: skip


def rows(d5, d11, d19, d22):
    """Surfaces 1 to 24: radius (0 is flat), thickness, index."""
    return [
        (48.335, 1.15, 1.84666),  # 1
        (27.09, 3.2, 1.48749),
        (-217.337, 0.2, None),
        (23.552, 2.3, 1.6968),
        (70.228, d5, None),  # 5
        (65.879, 1.0, 1.84862),
        (4.81, 3.13, None),
        (-11.695, 0.6, 1.804),
        (-79.58, 0.2, None),
        (17.486, 1.35, 1.94595),  # 10
        (-157.677, d11, None),
        (0.0, -0.2, None),
        (10.042, 1.65, 1.76753),
        (-37.51, 2.5, None),
        (31.005, 0.6, 1.92286),  # 15
        (9.117, 0.52, None),
        (-34.472, 1.2, 1.48749),
        (-8.198, -0.1, None),
        (0.0, d19, None),
        (12.715, 2.65, 1.48749),  # 20
        (-17.995, 0.6, 1.834),
        (-46.607, d22, None),
        (0.0, 0.7, 1.51633),
        (0.0, 1.09, None),  # 24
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
