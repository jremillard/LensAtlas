"""Projection television lens with field lens, 13.5 mm F/2.4, embodiment 3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 24
EPD = 0.68  # no value depends on it
DISTANCE = 1118.0  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    24: (-0.8425811, -4.3091435e-07, 2.064449e-10, 7.3364344e-12, -4.1993887e-14),
    26: (-1.077945, -5.5224757e-06, -4.186239e-08, -6.3429754e-11, 7.7374846e-14),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (70.21306, 1.439945, 1.72825),  # 1
    (48.29054, 8.367971, None),
    (64.5281, 1.200119, 1.78472),
    (45.21206, 11.43699, None),
    (89.31451, 11.90622, 1.761819),  # 5
    (-383.3717, 2.78592, None),
    (78.11034, 6.481605, 1.58913),
    (24.75586, 14.47902, None),
    (-83.51015, 1.200062, 1.51849),
    (37.77846, 18.8703, None),  # 10
    (155.2491, 12.39085, 1.60311),
    (-38.50033, 0.1999952, None),
    (-143.5822, 1.199808, 1.58913),
    (32.72458, 22.54605, None),
    (53.15846, 15.73388, 1.755199),  # 15
    (-511.9763, 5.819552, None),
    (-51.85663, 23.99732, 1.51742),
    (-48.7413, 9.999685, None),
    (-64.26419, 9.118378, 1.755199),
    (35.69465, 5.492919, 1.618),  # 20
    (-59.58768, 1.96161, None),
    (-314.3808, 2.0, 1.5927),
    (-994.1254, 1.893011, None),
    (52.42063, 17.86148, 1.66672),
    (-119.3357, 48.0, None),  # 25
    (30.0, 6.0, 1.5168),
    (0.0, 1.1, None),
    (0.0, 2.74, 1.471693),
    (0.0, 1.587231, None),  # 29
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
out["f_front"] = focal_length(build(ROWS[0:25], first=1))
print(json.dumps(out))
