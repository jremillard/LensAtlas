"""Zoom lens, 9 elements, 36 to 102 mm, f/2.76 to 5.83. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d16
    1: (25.9817, 7.104507),
    2: (10.186, 17.08978),
    3: (0.8, 33.89721),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    9: (-0.846599, -5.75872e-06, -2.97417e-08, -2.93123e-10, -6.23098e-13),
    15: (-0.709678, -1.7245e-05, 2.21186e-08, -5.20274e-10, 2.24882e-12),
}  # fmt: skip


def rows(d4, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (-78.592, 0.8, 1.883),  # 1
        (34.145, 1.303, None),
        (36.812, 3.613, 1.84666),
        (226.72, d4, None),
        (20.099, 7.89, 1.56138),  # 5
        (-37.519, 0.8, 1.72342),
        (-86.115, 2.21, None),
        (0.0, 1.0, None),
        (23.986, 5.751, 1.58904),
        (-22.289, 1.0, 1.84666),  # 10
        (40.092, 14.407, None),
        (58.823, 8.368, 1.7552),
        (-13.233, 1.0, 1.8475),
        (-175.759, 5.956, None),
        (-13.661, 1.2, 1.755),  # 15
        (-36.621, d16, None),  # 16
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
