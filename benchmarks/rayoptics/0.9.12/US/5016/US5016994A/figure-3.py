"""Projection television lens, 85 mm, NA 0.385, four aspheric surfaces. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-1.0, -1.09378e-06, 5.38097e-10, -8.52732e-13, 3.51637e-16, -7.05982e-20),
    3: (-1.0, -2.89795e-07, 5.86785e-10, -5.2329e-13, 2.18841e-16, -3.30159e-20),
    7: (-1.0, -8.48738e-08, -4.0703e-11, -1.34318e-14, 3.54263e-18, 2.84704e-21),
    8: (-1.0, -2.90482e-06, 3.57137e-10, 1.72751e-13, -3.19063e-16, 6.10782e-20),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (91.163852, 10.0, 1.49),  # 1
    (112.448, 21.9, None),
    (109.89615, 0.04, 1.57),
    (113.9212, 33.0, 1.592),
    (-51.28205, 3.4, 1.625),  # 5
    (-77.93017, 0.17, 1.57),
    (-74.272905, 60.14, None),
    (-41.782264, 3.0, 1.49),
    (0.0, 2.420254, None),  # 9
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
