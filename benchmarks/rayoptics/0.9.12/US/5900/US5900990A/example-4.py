"""Zoom lens, 4 elements, 39.12 to 112.7 mm, f/4.6 to 9.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 4  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d8
    1: (17.394, 7.871647),
    2: (11.592, 21.96965),
    3: (4.275, 73.21018),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16
    1: (0.0, 0.0, -0.0001581996, 0.0, -6.2891468e-07, 0.0, 4.5081049e-09, 0.0, 4.8280037e-11, 0.0, -1.8573952e-12, 0.0, 0.0, 0.0, 0.0),
    2: (0.0, 0.0, -0.0001296803, 0.0, -6.0624689e-07, 0.0, 2.4034124e-08, 0.0, -1.8970549e-10, 0.0, -1.0194745e-12, 0.0, 3.0711966e-15, 0.0, 1.4867138e-17),
    5: (0.0, -0.00025108199, 0.00019994239, -4.0573203e-05, 4.7522067e-06, 8.7073871e-08, -4.6485825e-08, -7.1508157e-10, 3.2203717e-10, 8.247953e-12, -1.6128747e-12, 3.3841061e-16, 5.936587e-16, 9.7281019e-17, 1.16619e-17),
    6: (0.0, -0.00024549862, 9.2761299e-05, -1.4237671e-05, -2.8057472e-07, 4.3586084e-08, 5.4211192e-08, -8.1915879e-09, -5.416261e-12, 3.5699098e-11, -9.0115909e-14, -7.485686e-14, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d8):
    """Surfaces 1 to 8: radius (0 is flat), thickness, index."""
    return [
        (28.588, 2.5, 1.92248),  # 1
        (19.267, 4.4, None),
        (62.389, 4.9, 1.51763),
        (-13.818, d4, None),
        (-38.469, 3.3, 1.5251),  # 5
        (-23.353, 4.88, None),
        (-10.527, 1.0, 1.713),
        (-37.697, d8, None),  # 8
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
