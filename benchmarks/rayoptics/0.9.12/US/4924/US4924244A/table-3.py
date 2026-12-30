"""Projection television lens with seven lenses, corrected for color, f = 94.63 mm. RayOptics 0.9.12.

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
    4: (-4.69768, 6.5614e-08, -1.3028e-09, 4.6592e-13, -5.617e-17),
    5: (0.435757, -1.3933e-06, -1.064e-09, 5.2906e-13, -9.1357e-17),
    10: (17.6203, 1.1842e-06, 1.1907e-09, 1.61449e-13, -3.2794e-16),
    11: (-11.6155, 8.5078e-07, 1.5334e-09, 3.9254e-13, -3.0965e-16),
    12: (-2.0021, -5.2545e-07, 5.9297e-10, -8.5108e-13, 3.5374e-16),
    15: (4.58135, 2.3355e-07, -1.1824e-10, 1.4486e-14, -5.5873e-19),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (995.773, 3.0, 1.6242),  # 1
    (200.0, 13.0, 1.6229),
    (-953.211, 2.0, None),
    (72.188, 8.61517, 1.4934),
    (65.172, 26.237, None),  # 5
    (100.16, 28.0, 1.6229),
    (-65.0, 2.4, 1.7921),
    (-102.162, 8.0, None),
    (0.0, 24.732, None),
    (-217.799, 8.55, 1.4934),  # 10
    (-104.931, 26.0, None),
    (-44.191, 3.67, 1.4934),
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
