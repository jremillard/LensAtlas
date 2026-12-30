"""Projection television lens, 5 lenses, F/1, f = 85.92 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 806.48  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-1.126, -8.962e-07, 3.131e-10, 2.479e-13, -8.831e-17),
    2: (0.0, -6.308e-07, 1.688e-09, -4.467e-13, 5.42e-17),
    3: (0.0, 7.541e-06, -3.216e-09, 8.173e-13, -1.173e-16),
    4: (0.0, 7.037e-06, -4.296e-09, 1.358e-12, -2.141e-16),
    7: (0.0, -1.887e-06, -3.089e-09, 1.007e-12, 1.71e-16),
    8: (0.0, -5.297e-07, -3.027e-09, 1.496e-12, 1.694e-17),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (88.484, 7.471, 1.492),  # 1
    (546.304, 10.706, None),
    (-83.215, 4.45, 1.492),
    (-134.831, 20.295, None),
    (64.648, 38.571, 1.519),  # 5
    (-156.679, 15.265, None),
    (790.572, 4.542, 1.491),
    (1261.573, 34.0, None),
    (-47.203, 3.2, 1.624),
    (0.0, 4.5, 1.433),  # 10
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
