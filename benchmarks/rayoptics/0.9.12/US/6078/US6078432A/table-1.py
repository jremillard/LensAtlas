"""Zoom lens, 9 elements, 23.29 to 87.1 mm, f/5.7 to 9.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d7, d15, d19
    1: (3.0, 0.9, 7.54, 4.584969),
    2: (4.3, 6.84, 1.6, 47.423921),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    14: (0.0021219, -8.940081e-05, -5.028311e-07, -7.458786e-09, -4.637929e-11),
    15: (-0.5020868, 8.322891e-05, 4.032301e-07, 1.014452e-08, 8.125708e-11),
    16: (-1.5317301, 4.588724e-05, 7.18906e-07, -8.209703e-10, -1.273897e-10),
    17: (0.2835692, -2.604726e-06, -2.800236e-07, -5.865696e-10, 2.339728e-11),
}  # fmt: skip


def rows(d6, d7, d15, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (28.81, 2.01, 1.64974),  # 1
        (-5162.409, 0.55, None),
        (-32.822, 1.07, 1.834),
        (43.806, 0.1, None),
        (10.335, 2.02, 1.48749),  # 5
        (40.429, d6, None),
        (0.0, d7, None),
        (-7.922, 1.0, 1.6388),
        (-11.303, 0.1, None),
        (13.285, 1.89, 1.48749),  # 10
        (-21.476, 0.57, None),
        (204.995, 1.0, 1.83401),
        (19.625, 0.29, None),
        (44.267, 1.78, 1.70043),
        (-15.55, d15, None),  # 15
        (-7.967, 1.4, 1.49023),
        (-11.149, 0.27, None),
        (-9.971, 1.3, 1.64542),
        (0.0, d19, None),  # 19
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
