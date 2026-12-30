"""Zoom lens, 4 elements, 29 to 53.3 mm, f/4.1 to 7.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d8
    1: (13.287, 6.233265),
    2: (8.172, 17.526125),
    3: (4.4, 32.844552),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (1.3111, 0.000112, 8.4687e-07, -1.2491e-08),
    2: (0.1805, 0.00027319, 2.8523e-06, 1.2017e-08),
    5: (-0.36333, 2.4033e-05, 1.1763e-07, 1.0013e-09),
    7: (-0.15039, -4.0555e-06, -1.9877e-07, 8.1245e-10),
}  # fmt: skip


def rows(d4, d8):
    """Surfaces 1 to 8: radius (0 is flat), thickness, index."""
    return [
        (-23.152, 3.2, 1.5834),  # 1
        (-128.929, 1.5, None),
        (47.394, 8.556, 1.51728),
        (-11.107, d4, None),
        (-19.81, 3.0, 1.5834),  # 5
        (-14.782, 5.5, None),
        (-10.603, 1.044, 1.8075),
        (-36.267, d8, None),  # 8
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
