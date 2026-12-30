"""Zoom lens, 6 elements, 39.3 to 102.1 mm, f/3.62 to 9.02. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d9, d13
    1: (1.5, 15.221, 7.641396),
    2: (7.505, 9.216, 21.78974),
    3: (14.647, 2.074, 64.177983),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16
    3: (0.0, 0.0, 8.0817e-06, 0.0, 4.7524e-08, 0.0, -9.0286e-11, 0.0, -3.5563e-12, 0.0, 4.0562e-15, 0.0, 0.0, 0.0, 0.0),
    5: (0.0, 0.0, -0.00012769, 0.0, -1.0537e-06, 0.0, 1.869e-09, 0.0, 7.1924e-11, 0.0, -1.5257e-12, 0.0, 0.0, 0.0, 0.0),
    6: (0.0, 0.0, -0.00010173, 0.0, -1.4103e-06, 0.0, 2.4573e-08, 0.0, -2.1112e-10, 0.0, -1.6323e-12, 0.0, 6.5829e-16, 0.0, 5.8947e-17),
    10: (0.0, -0.00046759, 0.00024869, -4.1484e-05, 4.4842e-06, 7.5332e-08, -4.5065e-08, -4.2511e-10, 3.3778e-10, 7.9128e-12, -2.0491e-12, 6.0303e-16, 6.4064e-16, 1.0109e-16, 1.1619e-17),
    11: (0.0, -0.00041109, 0.0001445, -1.1422e-05, -2.4553e-07, 4.0954e-08, 4.2801e-08, -6.7605e-09, 1.1349e-10, 3.0611e-11, -1.4557e-12, -1.5678e-15, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d9, d13):
    """Surfaces 1 to 13: radius (0 is flat), thickness, index."""
    return [
        (-28.31, 1.5, 1.80741),  # 1
        (-34.946, 1.5, None),
        (40.812, 2.0, 1.5168),
        (92.711, d4, None),
        (22.815, 2.5, 1.84506),  # 5
        (18.596, 3.865, None),
        (223.647, 4.9, 1.51728),
        (-14.626, 2.2, None),
        (0.0, d9, None),
        (-25.824, 2.733, 1.5834),  # 10
        (-21.854, 4.371, None),
        (-14.698, 1.0, 1.67),
        (-116.707, d13, None),  # 13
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, *terms],  # starts with r^1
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
