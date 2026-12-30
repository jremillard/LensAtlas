"""Zoom lens, 12 elements, 6.33 to 17.89 mm, f/3.61 to 3.82. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 0.32  # no value depends on it

POSITIONS = {  # d8, d13, d18, d21, d27
    1: (1.0, 9.51, 5.12, 1.8, 0.014607),
    2: (8.45, 2.07, 2.37, 4.55, 8.8e-05),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    15: (-0.3802766, -0.00027553991, 3.3240069e-06, 5.5701538e-07, -5.0446837e-09),
    16: (-0.0001231, 0.00024724718, 9.0326726e-06, 3.0573193e-07, 1.0336901e-08),
    24: (0.2181633, -0.00010160244, -5.6011557e-06, 5.2695311e-08, 9.2709251e-09),
    25: (-0.411653, -9.1744522e-05, -2.0826097e-05, 3.0080938e-07, -2.3342253e-08),
}  # fmt: skip


def rows(d8, d13, d18, d21, d27):
    """Surfaces 1 to 27: radius (0 is flat), thickness, index."""
    return [
        (43.544, 0.85, 1.92286),  # 1
        (16.0813, 2.39, None),
        (0.0, 11.0, 1.83481),
        (0.0, 0.1, None),
        (0.0, 2.5, 1.72916),  # 5
        (-29.9463, 0.1, None),
        (15.5242, 2.6, 1.6516),
        (-146.4572, d8, None),
        (-27.8128, 0.65, 1.804),
        (6.8198, 1.22, None),  # 10
        (-18.0172, 0.61, 1.51742),
        (6.5415, 1.78, 1.84666),
        (34.7274, d13, None),
        (0.0, 0.5, None),
        (5.7286, 2.02, 1.50842),  # 15
        (-28.4053, 0.3, None),
        (6.7366, 0.6, 1.84666),
        (5.0413, d18, None),
        (7.7654, 0.6, 1.92286),
        (4.9912, 2.68, 1.48749),  # 20
        (-53.1342, d21, None),
        (329.681, 1.35, 1.48749),
        (-27.6498, 1.5, None),
        (-7.0002, 0.8, 1.56865),
        (-11.8557, 3.92, None),  # 25
        (0.0, 1.0, 1.5168),
        (0.0, d27, None),  # 27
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
print(json.dumps(out))
