"""Projection television lens, 5 lenses, F/1, f = 84.62 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 806.7  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-1.0, -1.054e-06, 1.06e-10, 9.952e-13, -2.631e-16),
    2: (0.0, -7.342e-07, 1.375e-09, 4.902e-13, -1.054e-16),
    3: (0.0, 9.957e-06, -4.406e-09, 1.605e-12, -2.857e-16),
    4: (0.0, 9.054e-06, -5.361e-09, 1.989e-12, -3.855e-16),
    7: (0.0, -2.554e-06, 8.177e-10, -3.676e-12, 1.637e-15),
    8: (0.0, -1.854e-06, 2.04e-09, -4.488e-12, 2.168e-15),
    9: (-1.0, 5.018e-06, -5.007e-09, 2.482e-12, -3.817e-16),
    10: (-0.9, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (120.118, 9.0, 1.492),  # 1
    (8998.249, 15.795, None),
    (-58.816, 5.0, 1.492),
    (-84.281, 7.1, None),
    (62.391, 20.278, 1.519),  # 5
    (-863.923, 29.434, None),
    (391.064, 10.5, 1.491),
    (-131.373, 34.0, None),
    (-27.116, 3.2, 1.491),
    (-40.0, 5.0, 1.433),  # 10
    (0.0, 10.3, 1.542),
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
