"""Zoom lens, 6 elements, 102 to 195 mm, f/4.6 to 5.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d8, d9, d13
    1: (14.038, 1.0, 22.685, 35.420254),
    2: (24.559, 1.0, 12.137, 63.92522),
    3: (33.206, 1.0, 3.2, 104.519294),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16
    5: (0.0, 0.0, -2.6619e-05, 0.0, -1.0232e-07, 0.0, 3.3201e-10, 0.0, -3.9994e-12, 0.0, 1.2569e-14, 0.0, 0.0, 0.0, 0.0),
    6: (0.0, 0.0, -2.7935e-05, 0.0, -1.3216e-07, 0.0, 2.9134e-10, 0.0, -4.9551e-12, 0.0, 2.2885e-14, 0.0, 8.0357e-20, 0.0, 1.7989e-21),
    10: (0.0, -8.0386e-05, 2.6488e-05, -2.8564e-06, 1.3032e-07, -1.5229e-10, -6.3617e-10, -1.6606e-12, -1.8394e-12, 7.7273e-15, 1.159e-14, 1.4722e-19, 7.8203e-20, 6.1697e-21, 3.5458e-22),
    11: (0.0, -7.2161e-05, 1.6403e-05, -1.0134e-06, -1.6807e-08, 4.2257e-10, -3.2178e-10, -8.1465e-13, -4.5572e-13, 2.9893e-14, 2.2254e-15, -3.8277e-19, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d8, d9, d13):
    """Surfaces 1 to 13: radius (0 is flat), thickness, index."""
    return [
        (-180.196, 2.0, 1.74),  # 1
        (-2424.653, 0.971, None),
        (45.563, 5.0, 1.48749),
        (-1544.616, d4, None),
        (28.165, 5.0, 1.71736),  # 5
        (20.971, 4.934, None),
        (-111.559, 9.779, 1.48749),
        (-22.776, d8, None),
        (0.0, d9, None),
        (-32.151, 3.0, 1.7552),  # 10
        (-24.537, 2.5, None),
        (-23.781, 1.0, 1.72),
        (-139.601, d13, None),  # 13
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, *terms],  # starts with r^1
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
