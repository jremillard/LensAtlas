"""Zoom lens, 7 elements, 3.33 to 10 mm, f/2.8 to 5.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.17  # no value depends on it

POSITIONS = {  # d4, d10, d12, d18
    1: (6.53, 0.8, 1.62, 0.4931012),
    2: (3.4, 1.74, 3.82, 0.4448083),
    3: (0.8, 4.98, 3.17, 0.3650199),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, 0.003353, -0.00013909, 2.9292e-06),
    4: (0.0, -0.00037319, -2.0287e-05, -2.9914e-05),
    6: (0.0, -0.0010997, -6.8993e-05, -7.0612e-05),
    10: (0.0, 0.016914, 0.0023905, 0.001524),
    12: (0.0, 0.0044861, -0.0020142, 0.0002967),
    14: (0.0, 0.0014744, 9.6921e-05, -6.2413e-06),
}  # fmt: skip


def rows(d4, d10, d12, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (-11.89, 0.5, 1.6204),  # 1
        (2.98, 0.88, None),
        (5.23, 0.88, 1.7552),
        (13.77, d4, None),
        (0.0, 0.0, None),  # 5
        (2.79, 1.02, 1.6385),
        (-17.17, 0.1, None),
        (7.32, 0.79, 1.6204),
        (-5.9, 0.5, 1.74),
        (3.9, d10, None),  # 10
        (-28.77, 0.5, 1.4875),
        (4.65, d12, None),
        (8.95, 1.45, 1.6204),
        (-5.55, 0.1, None),
        (0.0, 1.44, 1.5477),  # 15
        (0.0, 0.8, None),
        (0.0, 0.6, 1.5163),
        (0.0, d18, None),  # 18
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
