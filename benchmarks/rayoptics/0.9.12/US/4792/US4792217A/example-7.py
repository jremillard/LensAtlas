"""Projection television lens, 5 lenses, F/1, f = 86.5 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 806.49  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-1.0, -1.426e-06, 2.968e-10, 3.034e-13, -9.823e-17),
    2: (0.0, -9.874e-07, 1.666e-09, -4.104e-13, 4.386e-17),
    3: (0.0, 7.703e-06, -3.199e-09, 7.223e-13, -6.171e-17),
    4: (0.0, 6.818e-06, -4.374e-09, 1.381e-12, -1.907e-16),
    7: (0.0, -2.303e-06, -2.919e-09, 2.047e-12, -2.029e-16),
    8: (0.0, -1.246e-06, -2.782e-09, 2.158e-12, -2.226e-16),
    9: (-1.0, -4.679e-08, -2.191e-09, 1.305e-12, -4.31e-16),
    10: (-0.9, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (104.28, 8.08, 1.492),  # 1
    (-952.5, 11.258, None),
    (-64.718, 5.0, 1.492),
    (-95.381, 22.033, None),
    (67.375, 32.992, 1.519),  # 5
    (-162.768, 17.436, None),
    (7213.703, 4.001, 1.491),
    (-3011.732, 34.0, None),
    (-34.408, 3.2, 1.491),
    (-36.0, 5.0, 1.433),  # 10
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
