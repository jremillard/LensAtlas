"""Zoom lens, 7 elements, 36.1 to 101.8 mm, f/3.7 to 8.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d11, d15
    1: (19.931, 15.818, 11.088964),
    2: (13.439, 5.604, 38.025751),
    3: (3.2, 3.0, 66.677179),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    5: (0.0, -2.1494e-05, -7.9914e-08, -4.2363e-10, -5.3532e-13, 2.2474e-14),
    12: (0.0, 1.0053e-05, -1.9089e-08, 4.0223e-10, 5.2816e-12, -3.8351e-14),
}  # fmt: skip


def rows(d4, d11, d15):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (2428.363, 1.5, 1.713),  # 1
        (16.251, 1.6, None),
        (17.906, 4.2, 1.6398),
        (63.604, d4, None),
        (14.696, 5.2, 1.62041),  # 5
        (-124.138, 0.25, None),
        (-649.697, 5.05, 1.84666),
        (13.93, 0.55, None),
        (21.323, 3.77, 1.68893),
        (-42.124, 1.0, None),  # 10
        (0.0, d11, None),
        (-58.12, 3.4, 1.5834),
        (-19.853, 3.1, None),
        (-15.334, 1.5, 1.6968),
        (-724.029, d15, None),  # 15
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
