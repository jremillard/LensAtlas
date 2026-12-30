"""Zoom lens, 6 elements, 7.06 to 20.32 mm, f/2.85 to 4.57. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.35  # no value depends on it

POSITIONS = {  # d4, d10, d12
    1: (16.27, 4.19, 6.31),
    2: (6.63, 5.17, 9.31),
    3: (0.5, 5.76, 15.47),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.041, -0.000222413, -4.77806e-06, 4.40948e-08, -5.2214e-09),
    6: (-0.467, -0.000212378, -2.05472e-06, -4.0723e-08, 0.0),
    7: (-10.674, 2.56263e-05, -1.58388e-06, 6.68314e-08, 0.0),
}  # fmt: skip


def rows(d4, d10, d12):
    """Surfaces 1 to 14: radius (0 is flat), thickness, index."""
    return [
        (-124.287, 0.9, 1.8061),  # 1
        (6.538, 1.6, None),
        (10.605, 2.0, 2.00069),
        (25.227, d4, None),
        (0.0, 0.0, None),  # 5
        (6.394, 2.0, 1.58913),
        (-30.898, 0.1, None),
        (6.209, 1.5, 1.56883),
        (6.845, 0.5, 1.92286),
        (4.023, d10, None),  # 10
        (17.797, 1.7, 1.48749),
        (-45.659, d12, None),
        (0.0, 0.86, 1.51633),
        (0.0, 0.4, None),  # 14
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
