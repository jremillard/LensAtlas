"""Projection television lens with seven lenses, corrected for color, f = 95.085 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 1.0  # no value depends on it
DISTANCE = 1008.0  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (-6.83879, 6.1196e-07, -1.2286e-09, 3.5442e-13, -3.7147e-17),
    5: (0.813655, -1.1438e-06, -7.2597e-10, 3.0261e-13, -6.2497e-17),
    10: (24.8279, 1.1732e-06, 9.1152e-10, 2.9704e-13, -3.3453e-16),
    11: (-10.6732, 7.657e-07, 1.3801e-09, 3.5329e-13, -3.0965e-16),
    12: (-2.31351, -7.9612e-07, 3.8242e-10, -5.5325e-13, 2.2152e-16),
    15: (4.58135, 2.3355e-07, -1.1824e-10, 1.4486e-14, -5.5873e-19),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (445.103, 3.0, 1.6242),  # 1
    (200.0, 13.0, 1.6229),
    (1081.915, 2.0, None),
    (76.114, 8.6151, 1.4934),
    (70.242, 25.53, None),  # 5
    (99.834, 28.0, 1.6229),
    (-65.0, 2.4, 1.7921),
    (-101.368, 8.0, None),
    (0.0, 26.45, None),
    (-235.523, 8.55, 1.4936),  # 10
    (-103.931, 26.0, None),
    (-43.561, 3.67, 1.4936),
    (-65.0, 10.9, 1.4446),
    (0.0, 13.4, 1.5399),
    (-341.28, 0.0, None),  # 15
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
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["magnification"] = magnification(lens)
out["bf"] = None  # this program cannot calculate it
print(json.dumps(out))
