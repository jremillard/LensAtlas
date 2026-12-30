"""Zoom lens, 6 elements, 5.81 to 15.98 mm, f/2.9 to 5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.29  # no value depends on it

POSITIONS = {  # d4, d10, d14
    1: (14.59, 5.38, 0.009159182),
    2: (7.24, 9.48, 0.01355219),
    3: (2.83, 16.26, 0.01095789),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    9: (-6.0453318, 0.0029793278, -0.00027004844, -1.5257602e-05, -1.7165122e-07),
    10: (-0.9971455, 0.0033602408, 1.0036066e-05, -1.7692234e-05, -1.3898743e-07),
}  # fmt: skip


def rows(d4, d10, d14):
    """Surfaces 1 to 14: radius (0 is flat), thickness, index."""
    return [
        (407.8429, 1.0, 1.80348),  # 1
        (5.7054, 2.19, None),
        (8.2507, 1.81, 1.92286),
        (13.8073, d4, None),
        (0.0, 0.4, None),  # 5
        (5.4784, 3.57, 1.713),
        (-5.4784, 0.56, 1.6668),
        (7.1924, 0.15, None),
        (6.0289, 1.05, 1.50869),
        (8.1296, d10, None),  # 10
        (19.8035, 1.77, 1.48749),
        (-34.6993, 3.92, None),
        (0.0, 0.91, 1.5168),
        (0.0, d14, None),  # 14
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
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
