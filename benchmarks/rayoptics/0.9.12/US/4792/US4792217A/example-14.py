"""Projection television lens, 5 lenses, F/1, f = 86.91 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 814.6  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-1.126, -1.515e-06, -7.488e-11, 1.747e-13, -3.014e-17),
    2: (0.0, -1.574e-06, 1.677e-09, -5.458e-13, 8.826e-17),
    3: (0.0, 7.897e-06, -2.863e-09, 8.784e-13, -1.438e-16),
    4: (0.0, 7.516e-06, -4.235e-09, 1.396e-12, -2.203e-16),
    7: (0.0, -1.427e-06, -3.186e-09, 4.335e-13, 9.215e-16),
    8: (0.0, -2.058e-07, -2.442e-09, 4.03e-13, 9.323e-16),
    12: (0.0, 6.791e-08, 8.234e-12, 7.362e-16, -3.245e-19),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (77.656, 6.25, 1.492),  # 1
    (241.508, 12.913, None),
    (-95.794, 4.796, 1.492),
    (-178.801, 20.666, None),
    (58.522, 30.013, 1.519),  # 5
    (-332.372, 10.831, None),
    (389.87, 4.5, 1.491),
    (-10442.473, 42.33, None),
    (-52.564, 3.2, 1.624),
    (0.0, 4.5, 1.433),  # 10
    (0.0, 10.3, 1.542),
    (-596.854, 0.0, None),  # 12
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
