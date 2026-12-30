"""Projection lens for a television tube, 65.714 mm, F/1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, -2.094e-06, -1.601e-09, -4.057e-13, 6.501e-16, 5.94e-19, -2.167e-22),
    2: (0.0, -1.809e-06, -1.532e-09, 5.851e-13, 1.435e-15, -1.322e-18, 7.946e-22),
    3: (0.0, 1.837e-06, 5.452e-10, 1.441e-13, -3.674e-16, 1.885e-19, -5.718e-23),
    4: (-1.0, 1.295e-06, 3.826e-10, -3.176e-13, -2.475e-16, 2.419e-19, -1.029e-22),
    7: (0.0, -5.413e-07, -2.915e-09, -1.622e-12, -2.339e-16, 2.514e-18, -6.678e-23),
    8: (0.01, 8.753e-07, -6.176e-10, -3.377e-12, 1.62e-15, -2.098e-20, 1.452e-21),
    12: (0.0, -1.233e-06, 5.939e-10, -9.726e-14, 4.616e-18, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (70.923, 7.0, 1.492),  # 1
    (149.223, 11.287, None),
    (-48.366, 6.0, 1.492),
    (-54.421, 0.63, None),
    (56.452, 20.0, 1.517),  # 5
    (-122.416, 20.4, None),
    (-528.353, 7.0, 1.492),
    (-92.237, 18.69, None),
    (-34.045, 4.0, 1.517),
    (-42.5, 1.94, 1.412),  # 10
    (0.0, 12.7, 1.527),
    (-500.0, 0.0, None),  # 12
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


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
