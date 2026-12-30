"""Projection lens, 7 elements, 171.6 mm, f/1.24. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 6
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, -2.231e-07, -2.793e-11, -7.227e-15, 9e-19),
    6: (0.0, -9.316e-08, -2.833e-11, -4.056e-15, 1e-18),
    10: (-3.0, 1.781e-07, -7.941e-12, 2.876e-16, -7e-19),
    11: (1.0, 3.784e-07, -2.058e-12, 6.466e-15, -4e-19),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (108.163, 20.0, 1.59142),  # 1
    (173.737, 6.0, None),
    (147.609, 8.5, 1.76859),
    (98.473, 12.6, None),
    (113.0, 20.0, 1.49354),  # 5
    (136.0, 47.4, None),
    (122.785, 38.0, 1.59142),
    (-116.908, 7.0, 1.79193),
    (-185.583, 15.0, None),
    (790.0, 20.0, 1.49354),  # 10
    (800.0, 58.8, None),
    (-80.551, 7.0, 1.62409),
    (0.0, 21.0, 1.4349),
    (0.0, 7.0, 1.53604),
    (0.0, 0.0002902995, None),  # 15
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
