"""Projection television lens with seven lenses, corrected for color, f = 96.273 mm. RayOptics 0.9.12.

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
    4: (-5.17223, 9.6934e-08, -1.313e-09, 4.6534e-13, -5.4223e-17),
    5: (0.601181, -1.4957e-06, -1.1439e-09, 5.9011e-13, -1.23e-16),
    10: (-4.25981, 1.3771e-06, 1.7486e-09, 1.3887e-13, -4.304e-16),
    11: (-11.4795, 1.1659e-06, 2.0934e-09, 6.7476e-13, -5.7628e-16),
    12: (-3.89908, -1.6263e-06, 9.5345e-10, -6.6968e-13, 2.2835e-16),
    15: (4.58135, 2.3355e-07, -1.1824e-10, 1.4486e-14, -5.5873e-19),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1371.482, 3.0, 1.6242),  # 1
    (200.0, 13.0, 1.6229),
    (-1218.133, 2.0, None),
    (72.532, 8.6151, 1.4934),
    (65.306, 24.6, None),  # 5
    (104.387, 26.0, 1.6229),
    (-55.0, 2.4, 1.6242),
    (-124.609, 8.0, None),
    (0.0, 26.819, None),
    (-213.74, 7.35, 1.4934),  # 10
    (-101.141, 30.0, None),
    (-48.145, 3.67, 1.4934),
    (-70.0, 10.9, 1.4446),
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
