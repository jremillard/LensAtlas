"""Camera lens, 9 elements, 21.7 mm, f/1.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    1: (1.49476, 2.33769e-06, -7.44088e-10, 5.77423e-13),
    14: (-1.6047, -1.82688e-06, 2.13164e-10, -2.75644e-12),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (88.844, 3.2, 1.49171),  # 1
    (29.088, 21.3, None),
    (58.534, 2.0, 1.60311),
    (24.639, 22.55, None),
    (59.014, 3.87, 1.84666),  # 5
    (187.002, 18.14, None),
    (-282.406, 4.81, 1.834),
    (-45.582, 12.42, None),
    (-27.721, 2.5, 1.84666),
    (63.534, 14.29, 1.6968),  # 10
    (-36.486, 0.7, None),
    (47.441, 14.28, 1.60311),
    (-184.453, 17.5, None),
    (47.738, 9.53, 1.49171),
    (-82.383, 3.96, None),  # 15
    (-38.379, 2.5, 1.51633),
    (-55191.055, 13.24035, None),  # 17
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
