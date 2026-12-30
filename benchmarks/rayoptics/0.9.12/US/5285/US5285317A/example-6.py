"""Zoom lens, 11 elements, 6.69 to 50.55 mm, f/1.72 to 2.45. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.33  # no value depends on it

POSITIONS = {  # d5, d10, d17, d21, d25
    1: (1.0, 13.668, 3.364, 1.102, 0.093477),
    2: (8.238, 6.429, 8.092, 3.612, 0.099083),
    3: (13.668, 1.0, 14.726, 2.408, 0.078135),
}

ASPHERES = {  # surface: K, A4, A6, A8
    12: (0.0, -0.00017924, 4.4485e-07, -2.2201e-08),
}  # fmt: skip


def rows(d5, d10, d17, d21, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (77.2217, 1.0, 1.78472),  # 1
        (24.51, 5.7, 1.60311),
        (-48.5222, 0.15, None),
        (18.7173, 3.4, 1.6223),
        (42.8639, d5, None),  # 5
        (92.6601, 0.8423, 1.60311),
        (6.7565, 2.5, None),
        (-7.3626, 0.8, 1.60311),
        (10.2105, 2.5, 1.84666),
        (95.7738, d10, None),  # 10
        (0.0, 1.5, None),
        (16.7262, 3.3, 1.60311),
        (-20.0243, 0.411, None),
        (9.1322, 3.583, 1.60311),
        (-63.343, 0.4364, None),  # 15
        (44.2932, 1.0, 1.78472),
        (6.2434, d17, None),
        (9.4023, 1.0, 1.60342),
        (6.1828, 0.5, None),
        (6.8117, 4.4, 1.5163),  # 20
        (-38.3674, d21, None),
        (0.0, 5.1, 1.54771),
        (0.0, 1.21, None),
        (0.0, 0.6, 1.48749),
        (0.0, d25, None),  # 25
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
