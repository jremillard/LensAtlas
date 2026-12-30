"""Zoom lens, 7 elements, 28.8 to 101.9 mm, f/4.1 to 8.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d5, d12, d16
    1: (17.162, 5.7, 14.118, 8.432836),
    2: (9.986, 5.7, 5.248, 35.11482),
    3: (2.3, 0.6, 3.1, 67.698997),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (0.0, -2.9926e-05, 3.3426e-07, -3.2306e-08, 5.9764e-10, -5.5497e-12),
    7: (0.0, 3.5204e-05, -8.204e-08, -1.8379e-08, 3.7274e-10, -4.1948e-12),
    13: (0.0, 3.3856e-05, -2.7886e-07, 8.9087e-09, -7.9899e-11, 3.5641e-13),
}  # fmt: skip


def rows(d4, d5, d12, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (606.516, 1.1, 1.78831),  # 1
        (18.766, 2.05, None),
        (20.729, 4.8, 1.74),
        (57.757, d4, None),
        (0.0, d5, None),  # 5
        (13.311, 3.8, 1.51728),
        (4989.519, 0.5, None),
        (-224.009, 4.05, 1.84666),
        (16.925, 1.25, None),
        (26.126, 3.8, 1.66446),  # 10
        (-22.103, 1.7, None),
        (0.0, d12, None),
        (-46.488, 4.05, 1.5834),
        (-19.003, 3.5, None),
        (-11.902, 1.0, 1.72),  # 15
        (-104.983, d16, None),  # 16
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
