"""Wide-angle lens, 4 elements, 2.41 mm, f/1.45. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.12  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-0.769079, 0.00270705, -0.000160653, 5.37853e-06, -8.15435e-08),
    4: (-1.71633, 0.00640322, -0.000166872, 8.18927e-06, -8.16843e-09),
    6: (-0.839844, -0.000185333, 8.59034e-06, -5.56907e-08, 0.0),
    7: (7.31789, -0.000446747, 3.81024e-05, -3.80322e-07, 0.0),
    8: (-3.70256, -0.000759605, 4.68472e-06, 3.51524e-07, -4.72965e-09),
    9: (1.20079, 0.000628101, -1.38486e-05, 7.14766e-07, 5.23355e-09),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (16.469, 0.8, 1.9109),  # 1
    (5.295, 2.6887, None),
    (17.5, 0.9756, 1.535),
    (4.389, 7.9059, None),
    (0.0, 0.7189, None),  # 5
    (8.442, 2.5904, 1.535),
    (-16.684, 2.0205, None),
    (9.468, 2.5, 1.535),
    (-10.381, 2.5, None),
    (0.0, 0.3, 1.5163),  # 10
    (0.0, 2.0, None),
    (0.0, 0.5, 1.5163),
    (0.0, 1.8, None),  # 13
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
