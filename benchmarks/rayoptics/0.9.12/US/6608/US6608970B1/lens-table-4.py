"""Zoom lens, 8 elements, 39.32 to 120.63 mm, f/5.6 to 12.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d9, d15
    1: (10.41, 8.007102),
    2: (4.97, 30.35908),
    3: (1.85, 69.6855),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    10: (0.0, 0.00013507, 1.5016e-06, -2.4143e-08, 2.3236e-10),
    11: (0.0, 4.2314e-05, 6.3704e-07, -1.3199e-08, 1.1577e-10),
}  # fmt: skip


def rows(d9, d15):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (17.6916, 2.5097, 1.64),  # 1
        (125.8189, 1.5, None),
        (-17.3146, 1.3, 1.83481),
        (19.256, 4.6896, 1.48749),
        (-17.0261, 0.3343, None),  # 5
        (25.8172, 1.3003, 1.816),
        (11.6066, 3.7788, 1.54072),
        (-16.9552, 1.0, None),
        (0.0, d9, None),
        (-50.5627, 2.1, 1.58423),  # 10
        (-34.5187, 3.6221, None),
        (-10.0258, 1.3676, 1.48749),
        (-15.5406, 1.9881, None),
        (-11.5945, 1.5, 1.72916),
        (-32.3698, d15, None),  # 15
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
