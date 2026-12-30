"""Wide projection lens with room for a folding mirror, 10.24 mm F/2.39, example 2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 550.0  # nm
STOP = 9
EPD = 0.51  # no value depends on it
DISTANCE = 678.85  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, 1.6442e-06, 2.2304e-10, -6.6167e-13, 1.7362e-16, 1.34e-19, -3.9567e-23),
    2: (-0.6, -5.0929e-06, -1.2402e-08, 2.1502e-11, -1.3932e-14, -9.7603e-17, 9.3406e-20),
    3: (-112.6, -1.8351e-05, 9.1143e-09, 1.7214e-11, -8.5963e-15, -1.3592e-17, 8.3751e-21),
    4: (-0.4, -3.9702e-06, 6.542e-09, 2.3357e-11, 4.2269e-14, -8.6816e-17, 4.1483e-21),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (292.4304, 5.0, 1.49357),  # 1
    (18.5443, 24.93, None),
    (-130.7688, 6.0, 1.49357),
    (38.0111, 39.84, None),
    (160.122, 12.2, 1.76603),  # 5
    (-40.998, 3.1, 1.74639),
    (-75.739, 26.89, None),
    (0.0, 23.8, None),
    (0.0, 6.0, None),
    (0.0, 16.71, None),  # 10
    (-143.472, 8.2, 1.4983),
    (-17.197, 1.59, 1.79155),
    (-39.448, 2.5, None),
    (40.186, 8.0, 1.62008),
    (-75.719, 0.3, None),  # 15
    (68.618, 1.84, 1.80354),
    (18.246, 12.5, 1.4983),
    (-59.637, 3.942, None),
    (0.0, 25.0, 1.51805),
    (0.0, 3.0, None),  # 20
    (0.0, 3.0, 1.48898),
    (0.0, 0.483, None),
    (0.0, 0.00073, None),  # 23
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
out["element_4"] = 1 / focal_length(build(ROWS[5:7], front=1.76603, first=6))
out["element_5"] = 1 / focal_length(build(ROWS[10:12], first=11))
out["element_6"] = 1 / focal_length(build(ROWS[11:13], front=1.4983, first=12))
out["element_7"] = 1 / focal_length(build(ROWS[13:15], first=14))
out["element_8"] = 1 / focal_length(build(ROWS[15:17], first=16))
out["element_9"] = 1 / focal_length(build(ROWS[16:18], front=1.80354, first=17))
print(json.dumps(out))
