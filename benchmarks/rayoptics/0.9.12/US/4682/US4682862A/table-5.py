"""Projection lens for a television tube, 56.397 mm, F/1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 4
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, -3.072e-06, -4.5e-09, -2.493e-12, 1.564e-15, 1.921e-18, -2.267e-22),
    2: (0.0, -4.22e-06, -4.618e-09, 1.231e-12, 2.687e-15, 8.029e-19, -8.214e-22),
    3: (0.0, 4.01e-06, -7.677e-11, -5.307e-13, -4.079e-16, 8.889e-20, 3.495e-22),
    4: (-1.0, 5.604e-06, 9.357e-10, -2.048e-12, -1.806e-15, -7.616e-20, 2.017e-21),
    7: (0.0, -2.685e-06, 4.095e-09, -1.118e-11, 6.657e-15, 1.994e-17, -1.745e-20),
    8: (0.01, 6.001e-07, 2.433e-09, -4.362e-13, 2.693e-16, 3.526e-18, 1.715e-21),
    9: (0.0, -6.225e-06, 9.927e-09, 1.517e-13, -6.698e-15, -2.089e-18, 2.064e-21),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (53.327, 7.778, 1.492),  # 1
    (138.425, 6.197, None),
    (-50.009, 5.556, 1.492),
    (-77.176, 0.484, None),
    (53.1, 15.507, 1.542),  # 5
    (-83.602, 13.899, None),
    (-117.679, 7.778, 1.492),
    (-54.614, 20.193, None),
    (-30.32, 6.0, 1.527),
    (-47.222, 5.0, 1.412),  # 10
    (-350.0, 6.0, 1.527),
    (-350.0, 0.0, None),  # 12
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
