"""US6509937B1: projection television lens, 74.687 mm, F/1.2, table 2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.1  # nm
STOP = 4
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d9, d13
    1: (770.61, 25.434, 0.0),
    2: (915.36, 24.706, 0.0),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, -1.7768e-06, -2.279e-09, -1.2882e-13, 3.9166e-16, 1.9154e-19, -1.0825e-22),
    2: (0.0, -2.1886e-07, -1.8196e-09, -1.784e-13, 5.4008e-16, 5.471e-19, -3.2177e-22),
    6: (0.0, -5.7432e-07, 9.1416e-10, -1.613e-13, -3.9323e-16, 7.6204e-21, 2.6195e-22),
    7: (0.0, -2.1947e-06, -1.876e-10, 7.8822e-15, 7.4217e-17, 9.8122e-20, 1.2726e-22),
    8: (0.0, -1.1227e-06, -1.1754e-09, 4.2781e-12, -3.7085e-15, 2.8301e-18, -1.0176e-21),
    9: (0.0, -9.9779e-09, 3.5422e-09, -5.7292e-12, 9.4726e-15, -6.1926e-18, 1.5989e-21),
    10: (0.0, -6.3885e-06, 1.4301e-08, -3.0081e-11, 3.4507e-14, -2.0734e-17, 4.8859e-21),
}  # fmt: skip


def rows(d9, d13):
    """Surfaces 1 to 13: radius (0 is flat), thickness, index."""
    return [
        (64.1696, 9.0, 1.49378),  # 1
        (72.5288, 6.8876, None),
        (0.0, 5.0, None),
        (95.908, 20.0, 1.59142),
        (-93.9611, 1.0, None),  # 5
        (161.3763, 8.0, 1.49378),
        (243.5344, 8.96862, None),
        (-328.7054, 10.0, 1.49378),
        (-96.1051, d9, None),
        (-44.4443, 4.0, 1.49378),  # 10
        (-45.0, 11.5, 1.4474),
        (0.0, 14.6, 1.56301),
        (-350.0, d13, None),  # 13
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
lens = build(table)
out["f_2"] = focal_length(lens)
lens = build(table, distance=distance)
out["magnification_2"] = magnification(lens)
print(json.dumps(out))
