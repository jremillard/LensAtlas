"""Zoom lens, 8 elements, 5.6 to 16.8 mm, f/2.8 to 5.35. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 0.28  # no value depends on it

POSITIONS = {  # d5, d12, d14
    1: (13.4631, 3.0, 3.2164),
    2: (7.5206, 3.7365, 8.4225),
    3: (2.0, 8.5914, 9.0882),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, 0.0005507, -1.8114e-06, 2.4842e-08),
    3: (0.0, 8.7085e-06, 1.9425e-06, 4.8464e-07),
    7: (0.0, -0.00057107, -1.135e-06, -1.5046e-07),
    16: (0.0, 0.0014347, -1.7252e-05, 4.0451e-07),
}  # fmt: skip


def rows(d5, d12, d14):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (-11.75, 8.3, 1.5091),  # 1
        (0.0, 1.22, None),
        (-5.35, 1.1, 1.7),
        (-33.69, 1.56, 1.7552),
        (-9.87, d5, None),  # 5
        (0.0, 0.0, None),
        (13.26, 1.58, 1.6204),
        (-16.59, 0.1, None),
        (6.22, 2.04, 1.4875),
        (-20.99, 0.1, None),  # 10
        (18.85, 1.1, 1.7552),
        (4.41, d12, None),
        (15.61, 1.3, 1.744),
        (6.41, d14, None),
        (26.05, 2.3, 1.5182),  # 15
        (-6.28, 0.16, None),
        (0.0, 1.2, 1.5163),
        (0.0, 1.34, 1.5477),
        (0.0, 0.3, None),
        (0.0, 0.75, 1.5163),  # 20
        (0.0, 1.19, None),  # 21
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
