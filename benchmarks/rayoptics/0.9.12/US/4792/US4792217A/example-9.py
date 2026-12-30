"""Projection television lens, 5 lenses, F/1, f = 88.43 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 806.83  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-2.15, -9.108e-07, 4.074e-10, 4.98e-13, -1.611e-16),
    2: (0.0, -8.191e-07, 2.086e-09, -3.519e-13, 2.851e-17),
    3: (0.0, 7.632e-06, -3.083e-09, 7.003e-13, -8.877e-17),
    4: (0.0, 7.359e-06, -4.455e-09, 1.414e-12, -2.344e-16),
    7: (0.0, -2.35e-06, 1.565e-10, -2.847e-12, 1.68e-15),
    8: (0.0, -1.361e-06, 9.928e-11, -2.2e-12, 1.397e-15),
    9: (-1.0, 1.12e-06, -1.337e-09, 7.709e-13, -1.685e-16),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (95.052, 8.5, 1.492),  # 1
    (604.632, 11.057, None),
    (-103.317, 4.214, 1.492),
    (-231.734, 15.346, None),
    (73.227, 28.207, 1.519),  # 5
    (-200.75, 24.67, None),
    (-618.812, 6.0, 1.491),
    (-124.363, 36.806, None),
    (-42.371, 3.2, 1.491),
    (-63.0, 5.0, 1.433),  # 10
    (0.0, 12.0, 1.542),
    (-280.0, 0.0, None),  # 12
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
