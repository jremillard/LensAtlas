"""Zoom projection lens, 13 elements, 332.18 to 538.06 mm, f/3.9 to 4.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d14, d25, d27
    1: (8.46, 95.45, 5.0, 376.4585),
    2: (9.31, 46.48, 53.11, 376.4765),
    3: (14.46, 3.53, 90.92, 376.4948),
    4: (7.65, 70.48, 30.77, 376.4783),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (-0.313155, 2.324e-10, -1.7032e-12, -3.51876e-16, -4.50171e-20),
    9: (0.285233, 6.4464e-08, -1.87939e-12, -2.72072e-15, 1.85391e-19),
    25: (0.349161, 1.53605e-08, 3.36534e-13, -7.86741e-16, 1.07456e-19),
}  # fmt: skip


def rows(d8, d14, d25, d27):
    """Surfaces 1 to 27: radius (0 is flat), thickness, index."""
    return [
        (130.153, 7.2, 1.64769),  # 1
        (93.623, 0.04, None),
        (93.625, 32.0, 1.497),
        (0.0, 3.0, None),
        (1888.468, 9.0, 1.497),  # 5
        (-786.327, 1.0, None),
        (96.74, 9.0, 1.60311),
        (101.405, d8, None),
        (132.593, 4.0, 1.60311),
        (59.833, 24.51, None),  # 10
        (-103.743, 4.0, 1.6968),
        (246.03, 1.17, None),
        (152.584, 9.5, 1.80518),
        (1822.449, d14, None),
        (0.0, 1.0, None),  # 15
        (229.55, 8.5, 1.63854),
        (-4881.298, 10.58, None),
        (-103.395, 4.5, 1.58144),
        (-151.422, 32.83, None),
        (-1491.458, 4.8, 1.69895),  # 20
        (229.497, 5.22, None),
        (1655.739, 11.6, 1.48749),
        (-218.76, 0.2, None),
        (345.168, 18.0, 1.48749),
        (-151.0, d25, None),  # 25
        (0.0, 15.0, 1.51633),
        (0.0, d27, None),  # 27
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
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
print(json.dumps(out))
