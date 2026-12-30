"""Projection television lens with 10 lenses, for several screen sizes, f = 133.35 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d2, d13, d15
    1: (3275.0, 19.01, 20.03, 17.81),
    2: (8199.1, 18.73, 22.12, 12.92),
    3: (1678.7, 19.25, 17.18, 25.41),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -2.9602e-07, -1.9292e-11, -4.0466e-15, 8.8136e-19),
    2: (0.0, -1.1035e-07, 3.246e-11, -4.6651e-16, 1.8105e-19),
    3: (0.0, 1.2609e-06, -1.4992e-10, 1.9801e-14, -3.8291e-19),
    4: (0.0, 9.7736e-07, -1.8179e-10, 1.483e-14, 4.9897e-19),
    14: (0.0, 5.3436e-07, -5.4461e-11, -8.7274e-15, -4.5432e-19),
    15: (0.0, 8.045e-07, -3.9599e-11, 6.4848e-15, -2.9288e-18),
    16: (0.0, -7.3327e-07, 1.3672e-10, -1.4779e-15, 1.0596e-18),
    17: (0.0, -4.9779e-07, 6.3455e-11, 4.3503e-14, -1.2229e-17),
    18: (0.0, 7.4894e-08, 7.4215e-11, 3.7655e-14, -1.0526e-17),
}  # fmt: skip


def rows(d2, d13, d15):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (201.41, 9.0, 1.4922),  # 1
        (2800.2, d2, None),
        (-107.2, 8.0, 1.4922),
        (-157.22, 0.5, None),
        (700.03, 6.0, 1.6241),  # 5
        (278.34, 21.58, None),
        (121.22, 36.41, 1.5914),
        (-182.59, 6.0, 1.8126),
        (-4984.4, 0.9, None),
        (141.5, 15.49, 1.5914),  # 10
        (2555.6, 1.0, None),
        (268.54, 10.05, 1.4922),
        (0.0, d13, None),
        (-7823.1, 6.0, 1.4922),
        (1269.4, d15, None),  # 15
        (861.06, 6.0, 1.4922),
        (746.13, 36.89, None),
        (-58.086, 4.0, 1.4922),
        (-63.635, 8.0, 1.4447),
        (0.0, 6.5, 1.5713),  # 20
        (0.0, 0.0, None),  # 21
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


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
lens = build(table, distance=distance)
out["magnification_1"] = magnification(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["magnification_2"] = magnification(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, distance=distance)
out["magnification_3"] = magnification(lens)
out["bf_1"] = None  # this program cannot calculate it
out["bf_2"] = None  # this program cannot calculate it
out["bf_3"] = None  # this program cannot calculate it
print(json.dumps(out))
