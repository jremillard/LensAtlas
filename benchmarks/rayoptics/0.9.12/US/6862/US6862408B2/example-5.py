"""Zoom lens, 6 elements, 4.401 to 12.8 mm, f/2.92 to 4.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.22  # no value depends on it

POSITIONS = {  # d4, d10, d12
    1: (24.3, 1.5, 2.91),
    2: (9.63, 5.76, 2.69),
    3: (2.0, 14.17, 1.0),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.59, -1.00944e-05, 1.47776e-09, 1.53887e-08, -1.91708e-10),
    6: (0.0, -0.000283702, 3.75075e-07, -9.53163e-07, 3.40481e-09),
    10: (-2.651, 5.36943e-09, -1.9744e-11, -1.52527e-09, -1.68233e-15),
}  # fmt: skip


def rows(d4, d10, d12):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (36.437, 0.9, 1.6935),  # 1
        (6.102, 4.45, None),
        (10.424, 2.5, 1.84666),
        (14.41, d4, None),
        (0.0, 0.8, None),  # 5
        (5.672, 2.38, 1.7725),
        (14.357, 1.96, 1.84666),
        (4.57, 2.33, None),
        (9.382, 2.78, 1.497),
        (-12.963, d10, None),  # 10
        (12.128, 2.3, 1.497),
        (-293675319.751, d12, None),
        (0.0, 1.44, 1.54771),
        (0.0, 0.8, None),
        (0.0, 0.8, 1.51633),  # 15
        (0.0, 1.2, None),  # 16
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
