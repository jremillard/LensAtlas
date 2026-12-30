"""Zoom lens for an instant camera, 84-217 mm, F/10. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.1  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d11, d13
    1: (56.512, 2.98, 150.01),
    2: (30.802, 5.516, 150.011),
    3: (8.902, 10.179, 150.016),
    4: (0.166, 13.774, 150.022),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    7: (-2.0, -1.3501e-05, -3.6849e-08, 1.4171e-10, -1.1897e-13, -5.54e-15, 1.3771e-17),
}  # fmt: skip


def rows(d6, d11, d13):
    """Surfaces 1 to 13: radius (0 is flat), thickness, index."""
    return [
        (51.6505, 2.0, 1.69401),  # 1
        (24.963, 8.45088, None),
        (-273.0997, 2.0, 1.59142),
        (48.1838, 0.01338, None),
        (36.2373, 4.33358, 1.633),  # 5
        (77.9128, d6, None),
        (49.9913, 1.5, 1.49354),
        (-1491.0411, 0.0, None),
        (27.8996, 9.0, 1.48914),
        (-19.9804, 1.0, 1.765),  # 10
        (-26.929, d11, None),
        (-301.1807, 1.20072, 1.657),
        (20.2215, d13, None),  # 13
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
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
print(json.dumps(out))
