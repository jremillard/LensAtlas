"""Zoom lens, 2 elements, 39.3 to 68.2 mm, f/11. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d4
    1: (22.269, 11.355173),
    2: (10.239, 35.987938),
    3: (1.103, 68.411519),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (1.5773, -0.00014641, -9.2491e-07, -5.9986e-08, 6.4032e-10, 6.3058e-12),
    2: (0.4823, 3.8426e-05, -4.0152e-07, -2.7019e-09, 1.4298e-11, 1.9323e-12),
    3: (2.0209, 3.535e-05, -4.0566e-07, 3.0804e-09, -4.3954e-11, 1.9676e-13),
    4: (5.9226, 1.0607e-05, 1.7452e-07, -3.0688e-09, 1.0826e-11, -8.7607e-15),
}  # fmt: skip


def rows(d2, d4):
    """Surfaces 1 to 4: radius (0 is flat), thickness, index."""
    return [
        (-36.353, 9.127, 1.4914),  # 1
        (-11.768, d2, None),
        (-31.942, 5.642, 1.584),
        (-275.664, d4, None),  # 4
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
