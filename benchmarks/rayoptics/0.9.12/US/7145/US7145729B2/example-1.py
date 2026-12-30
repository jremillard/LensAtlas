"""Wide projection lens with room for a folding mirror, 6.741 mm F/2, example 1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.1  # nm
STOP = 9
EPD = 0.34  # no value depends on it
DISTANCE = 619.126  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-1.0, 2.1969e-06, 2.9936e-11, -2.6514e-15, -2.0313e-17, -5.2891e-20, 2.9129e-23),
    2: (-1.0, 3.5159e-07, 2.7713e-09, 1.9561e-11, 6.0035e-15, -1.2653e-17, -1.1696e-20),
    3: (-1.0, -7.51e-06, 8.6419e-09, 1.4519e-11, -2.3027e-14, -2.9317e-17, 3.9803e-20),
    4: (-1.0, 8.6601e-06, -2.9508e-08, 1.1144e-10, 3.5937e-14, -5.556e-16, 4.6766e-19),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (447.5631, 6.5, 1.49378),  # 1
    (18.9921, 24.42521, None),
    (-98.796, 5.0, 1.49378),
    (25.7576, 18.2015, None),
    (-238.2862, 2.8, 1.62033),  # 5
    (46.197, 10.0, 1.83932),
    (-66.8182, 29.35394, None),
    (0.0, 30.0, None),
    (0.0, 4.81498, None),
    (0.0, 5.7, None),  # 10
    (748.1551, 6.8, 1.49845),
    (-14.4385, 1.2, 1.80811),
    (410.3233, 0.2, None),
    (52.548, 6.8, 1.62067),
    (-26.1804, 0.2, None),  # 15
    (-3176.878, 1.2, 1.80811),
    (19.7141, 9.0, 1.49845),
    (-45.6452, 0.2, None),
    (27.0537, 6.5, 1.52033),
    (-105.1618, 4.0, None),  # 20
    (0.0, 30.5, 1.51872),
    (0.0, 4.0, None),
    (0.0, 3.0, 1.48915),
    (0.0, 0.43488, None),  # 24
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


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["magnification"] = magnification(lens)
out["element_1"] = 1 / focal_length(build(ROWS[0:2], first=1))
out["element_2"] = 1 / focal_length(build(ROWS[2:4], first=3))
out["element_3"] = 1 / focal_length(build(ROWS[4:6], first=5))
out["element_4"] = 1 / focal_length(build(ROWS[5:7], front=1.62033, first=6))
out["element_5"] = 1 / focal_length(build(ROWS[10:12], first=11))
out["element_6"] = 1 / focal_length(build(ROWS[11:13], front=1.49845, first=12))
out["element_7"] = 1 / focal_length(build(ROWS[13:15], first=14))
out["element_8"] = 1 / focal_length(build(ROWS[15:17], first=16))
out["element_9"] = 1 / focal_length(build(ROWS[16:18], front=1.80811, first=17))
out["element_10"] = 1 / focal_length(build(ROWS[18:20], first=19))
print(json.dumps(out))
