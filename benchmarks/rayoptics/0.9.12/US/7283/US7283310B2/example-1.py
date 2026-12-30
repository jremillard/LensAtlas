"""Zoom lens, 10 elements, 8.026 to 38.83 mm, f/2.88 to 4.39. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 0.4  # no value depends on it

POSITIONS = {  # d3, d9, d16, d18
    1: (0.8, 18.16, 8.63, 2.68),
    2: (10.39, 6.64, 10.11, 5.7),
    3: (19.17, 1.67, 19.99, 3.48),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    11: (-0.392, -5.42519e-05, -7.99687e-06, 6.60675e-07, -1.95317e-08, 0.0, 0.0),
    12: (0.0, 4.18583e-06, -9.94224e-06, 8.61195e-07, -2.49912e-08, 0.0, 0.0),
    17: (0.0, -0.000211365, -2.70713e-06, 3.4836e-07, -1.13679e-08, -1.43708e-10, 6.12273e-12),
    18: (0.0, -0.000244874, 6.46769e-06, -2.13764e-07, -7.27999e-11, 3.7289e-11, -6.98251e-13),
}  # fmt: skip


def rows(d3, d9, d16, d18):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (26.052, 1.0, 1.84666),  # 1
        (18.749, 3.2, 1.713),
        (129.413, d3, None),
        (44.225, 0.9, 1.883),
        (8.187, 2.5, None),  # 5
        (0.0, 0.85, 1.883),
        (15.273, 1.09, None),
        (13.756, 2.0, 1.92286),
        (56.639, d9, None),
        (0.0, 1.0, None),  # 10
        (13.96, 2.0, 1.7433),
        (-35.983, 0.5, None),
        (6.486, 2.25, 1.6968),
        (21.204, 0.01, 1.56384),
        (21.204, 0.8, 1.84666),  # 15
        (4.83, d16, None),
        (11.548, 2.74, 1.52542),
        (218.908, d18, None),
        (0.0, 0.95, 1.54771),
        (0.0, 0.6, None),  # 20
        (0.0, 0.5, 1.51633),
        (0.0, 1.0, None),  # 22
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


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
