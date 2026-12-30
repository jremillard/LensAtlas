"""Zoom lens, 7 elements, 5.817 to 17.423 mm, f/2.8 to 5.12. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.29  # no value depends on it

POSITIONS = {  # d4, d12, d14, d16
    1: (14.832, 4.051, 2.89, 1.135546),
    2: (6.799, 10.6, 1.75, 1.119135),
    3: (1.097, 18.856, 1.82, 1.098017),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.817589, 3.43794e-05, 3.12408e-07, -1.38434e-08, 3.13288e-10),
    6: (-0.103669, -0.000180096, -9.49587e-06, 1.06823e-06, -5.88664e-08),
    13: (0.0, -8.69685e-05, 7.80173e-06, -2.22915e-07, 1.51594e-09),
}  # fmt: skip


def rows(d4, d12, d14, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (225.905, 1.5, 1.75016),  # 1
        (5.766, 2.663, None),
        (11.648, 1.63, 1.84666),
        (30.495, d4, None),
        (0.0, 0.9, None),  # 5
        (7.161, 1.68, 1.80431),
        (126.608, 0.489, None),
        (11.95, 1.87, 1.7433),
        (-27.949, 0.7, 1.84666),
        (5.026, 0.629, None),  # 10
        (84.504, 1.2, 1.834),
        (-20.572, d12, None),
        (16.576, 1.9, 1.66556),
        (-67.979, d14, None),
        (0.0, 2.3, 1.5168),  # 15
        (0.0, d16, None),  # 16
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
