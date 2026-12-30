"""Zoom lens, 7 elements, 7.86 to 22.52 mm, f/1.86 to 3.04. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 0.39  # no value depends on it

POSITIONS = {  # d3, d9, d11
    1: (21.8, 6.3, 1.64),
    2: (9.68, 7.92, 3.31),
    3: (1.69, 17.36, 4.99),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, 0.000170392, -2.36418e-06, 1.14962e-08, 3.13033e-10, -5.19506e-12, 2.48049e-14),
    3: (0.0, 0.000133513, -1.87741e-06, 1.49663e-08, 3.63709e-11, 0.0, 0.0),
    4: (0.597, -0.000174298, -1.34175e-06, -8.12069e-08, -2.96234e-09, 0.0, 0.0),
    5: (0.0, -7.7674e-05, -8.1852e-07, -1.51793e-07, -4.25649e-10, 0.0, 0.0),
    10: (0.0, -0.000334112, 1.72489e-06, -1.12625e-07, 0.0, 0.0, 0.0),
    11: (0.0, -0.000682941, 3.40824e-06, -5.60943e-08, 0.0, 0.0, 0.0),
    12: (0.0, -0.00184764, 5.24923e-05, -3.73324e-06, 1.00779e-07, 0.0, 0.0),
}  # fmt: skip


def rows(d3, d9, d11):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (-29.732, 0.9, 1.6935),  # 1
        (14.601, 1.8, 1.83918),
        (27.894, d3, None),
        (12.843, 2.2, 1.7432),
        (-99.138, 0.8, None),  # 5
        (0.0, 0.2, None),
        (7.183, 2.15, 1.883),
        (29.767, 0.5, 1.8081),
        (5.037, d9, None),
        (10.779, 2.57, 1.6935),  # 10
        (42.476, d11, None),
        (40.0, 1.0, 1.52542),
        (30.242, 1.0, None),
        (0.0, 0.74, 1.54771),
        (0.0, 0.5, None),  # 15
        (0.0, 0.5, 1.51633),
        (0.0, 0.41, None),  # 17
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
