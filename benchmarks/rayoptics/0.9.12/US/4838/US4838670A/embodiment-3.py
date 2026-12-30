"""Projection television lens, 5 lenses, F/1, f = 90 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 836.94  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (1.34892, -1.02937e-06, -3.81837e-10, -1.37352e-13, 0.0),
    2: (0.0, -3.92904e-07, -5.45776e-11, -1.07311e-13, 0.0),
    3: (0.0, 8.07718e-08, 2.23693e-10, -2.53365e-14, 0.0),
    8: (0.0, -1.59851e-08, -1.46401e-10, 4.9807e-14, 0.0),
    9: (-3.74612, -5.95154e-06, 1.5091e-09, -5.12277e-13, -4.25745e-17),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (99.992, 16.0, 1.49425),  # 1
    (-167.517, 17.14, None),
    (-135.098, 3.5, 1.62444),
    (80.274, 4.23, None),
    (92.884, 30.0, 1.64275),  # 5
    (-114.641, 1.0, None),
    (147.04, 15.0, 1.49425),
    (-159.356, 46.26, None),
    (-43.585, 3.5, 1.49425),
    (0.0, 13.0, 1.4119),  # 10
    (0.0, 11.5, 1.5423),
    (0.0, 0.0, None),  # 12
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
