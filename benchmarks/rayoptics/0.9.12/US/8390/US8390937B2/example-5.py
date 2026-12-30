"""Zoom lens, 9 elements, 7.004 to 32.883 mm, f/3.65 to 5.78. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 0.35  # no value depends on it

POSITIONS = {  # d3, d9, d16, d18, d22
    1: (1.2, 18.23131, 5.3088, 2.62271, 0.617242),
    2: (7.20901, 9.11522, 6.707, 4.12271, 0.600336),
    3: (11.92124, 2.01663, 15.07343, 3.12271, 0.583684),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (-3.5841, 0.0015753, -2.5713e-05, 7.658e-07, -6.4884e-09),
    11: (-0.477, -0.00022096, 8.476e-06, -1.7075e-06, 1.1473e-07),
    17: (2.7055, -0.00048396, -2.1917e-05, 1.0346e-06, -6.3119e-08),
}  # fmt: skip


def rows(d3, d9, d16, d18, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (18.5517, 0.9, 1.945944),  # 1
        (15.2389, 3.3, 1.64),
        (173.1, d3, None),
        (112.314, 1.0, 1.8061),
        (6.5795, 2.8, None),  # 5
        (-33.4717, 0.7, 1.754998),
        (22.3997, 0.2, None),
        (12.401, 1.9, 1.808095),
        (171.6781, d9, None),
        (0.0, 1.5, None),  # 10
        (9.5483, 1.7, 1.58913),
        (-17.895, 0.2, None),
        (6.396, 2.7, 1.49782),
        (31.641, 1.1, 1.795041),
        (4.633, 1.0, None),  # 15
        (0.0, d16, None),
        (9.5068, 1.7, 1.51633),
        (38.0774, d18, None),
        (0.0, 0.553, 1.54437),
        (0.0, 0.513, None),  # 20
        (0.0, 0.5, 1.51633),
        (0.0, d22, None),  # 22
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
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
