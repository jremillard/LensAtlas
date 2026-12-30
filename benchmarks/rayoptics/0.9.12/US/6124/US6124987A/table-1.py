"""Zoom lens, 6 elements, 6.7037 to 15.3805 mm, f/3.6 to 4.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.33  # no value depends on it

POSITIONS = {  # d4, d11, d13, d15
    1: (18.68535, 4.88104, 0.63908, 0.997395),
    2: (6.42733, 4.88104, 3.57895, 0.989509),
    3: (1.09696, 4.88104, 6.5119, 0.978372),
    4: (18.68535, 4.68233, 0.83634, 0.997715),
    5: (6.42733, 4.52658, 3.93174, 0.990504),
    6: (1.09696, 4.32696, 7.0649, 0.979763),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (-0.001757, 9.90873e-05, -2.00869e-07, 1.40207e-08),
    8: (0.420381, -0.00100168, -3.28953e-05, -1.21162e-05),
    9: (0.007376, 0.000376257, 2.92713e-05, -1.67233e-05),
}  # fmt: skip


def rows(d4, d11, d13, d15):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (31.61388, 0.8, 1.806104),  # 1
        (6.6992, 3.333658, None),
        (9.75023, 1.76665, 1.844231),
        (14.25825, d4, None),
        (5.52754, 1.803327, 1.611211),  # 5
        (-90.92692, 0.2, None),
        (0.0, 1.300343, None),
        (7.39258, 1.382405, 1.75512),
        (25.97164, 0.313509, None),
        (-36.86126, 0.8, 1.84666),  # 10
        (4.85096, d11, None),
        (16.31553, 1.77475, 1.606357),
        (-26.28146, d13, None),
        (0.0, 2.9, 1.5168),
        (0.0, d15, None),  # 15
    ]


def build(table, distance=1e10, front=1.0, first=1):
    """first: number of the first row in the lens."""
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
    sm.gaps[0].medium = ConstantIndex(front, "front")
    for i, (radius, thickness, index) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, index] if index else [radius, thickness])
        if i == min(STOP, len(table)):
            sm.set_stop()
        if first + i - 1 in ASPHERES:
            conic, *terms = ASPHERES[first + i - 1]
            sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, *terms],  # starts with r^2
            )
    opm.update_model()
    return opm


def focal_length(opm):
    """1 / power, also if the media in front and behind are not air."""
    return 1 / float(opm["analysis_results"]["parax_data"].fod.power)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["f_g1"] = focal_length(build(table[0:4], first=1))
out["f_g2"] = focal_length(build(table[4:13], first=5))
out["f_e6"] = focal_length(build(table[11:13], first=12))
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
