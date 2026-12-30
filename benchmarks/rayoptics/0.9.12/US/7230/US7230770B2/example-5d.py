"""Projection lens for flat display panels, wide angle. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 0.34  # no value depends on it
DISTANCE = 619.6  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-1.0, 1.573296e-06, 1.084597e-10, 7.507104e-14, -3.717748e-17, -5.67873e-20, 2.92533e-23),
    2: (-1.0, 2.763696e-06, -2.069976e-09, 1.670854e-11, -4.259983e-15, -1.309383e-17, 7.756839e-21),
    3: (-1.0, -5.272663e-06, 6.008307e-09, 9.992468e-13, -7.414077e-15, 1.731344e-17, -3.145772e-20),
    4: (-1.0, 7.421035e-06, -4.357193e-08, 1.349906e-10, -8.954613e-14, 2.181588e-16, -1.027464e-18),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (143.808, 6.5, 1.491738),  # 1
    (24.827, 31.73394, None),
    (-93.636, 5.0, 1.491738),
    (18.5567, 36.63995, None),
    (145.3704, 6.5, 1.833995),  # 5
    (-78.059, 20.07211, None),
    (0.0, 30.0, None),
    (0.0, 6.22434, None),
    (0.0, 5.2, None),
    (-88.7908, 6.6, 1.496998),  # 10
    (-15.2122, 1.2, 1.833995),
    (-83.8144, 0.7, None),
    (112.2493, 6.5, 1.617998),
    (-31.5608, 0.61279, None),
    (53.004, 1.2, 1.7725),  # 15
    (23.2202, 10.0, 1.496998),
    (-56.3548, 0.2, None),
    (29.3936, 5.5, 1.51742),
    (150.562, 5.03248, None),
    (0.0, 16.5, 1.5168),  # 20
    (0.0, 5.0, None),
    (0.0, 3.0, 1.5094),
    (0.0, 0.48323, None),  # 23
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["image"] = focus(lens)
out["magnification"] = magnification(lens)
print(json.dumps(out))
