"""Objective for DVD and CD, CD, 3.07 mm, NA 0.45. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.15  # no value depends on it
DISTANCE = 53.364  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-1.6813, 0.022355, -0.00066092, -8.2995e-05, 0.0001458, -3.3081e-05, -2.0662e-07),
    2: (4.4788, 0.02263, -0.010134, 0.0057698, -0.0024327, 0.00053029, -4.6673e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.8936, 1.72, 1.5254),  # 1
    (-7.4933, 1.53, None),
    (0.0, 1.2, 1.5706),
    (0.0, 0.0026912, None),  # 4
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
print(json.dumps(out))
