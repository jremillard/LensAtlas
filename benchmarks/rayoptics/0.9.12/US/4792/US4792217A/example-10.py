"""Projection television lens, 5 lenses, F/1, f = 89.6 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 806.95  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-2.215, -9.028e-07, 4.253e-10, 4.999e-13, -1.635e-16),
    2: (0.0, -8.564e-07, 2.115e-09, -3.435e-13, 2.973e-17),
    3: (0.0, 7.618e-06, -3.053e-09, 7.099e-13, -8.882e-17),
    4: (0.0, 7.405e-06, -4.443e-09, 1.42e-12, -2.374e-16),
    7: (0.0, -2.356e-06, 2.064e-10, -2.734e-12, 1.421e-15),
    8: (0.0, -1.427e-06, 3.364e-10, -2.284e-12, 1.258e-15),
    9: (-1.0, 5.507e-07, -6.47e-10, 4.777e-13, -9.715e-17),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (96.915, 8.306, 1.492),  # 1
    (508.348, 10.991, None),
    (-105.561, 4.071, 1.492),
    (-237.233, 11.387, None),
    (74.461, 30.878, 1.519),  # 5
    (-209.527, 26.303, None),
    (-858.553, 6.864, 1.491),
    (-119.865, 36.0, None),
    (-49.895, 3.2, 1.491),
    (-65.0, 5.0, 1.433),  # 10
    (0.0, 13.0, 1.542),
    (-200.0, 0.0, None),  # 12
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
