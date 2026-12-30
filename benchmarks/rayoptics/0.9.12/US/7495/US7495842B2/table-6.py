"""Zoom projection lens, 12 elements, 15.89 to 30.68 mm, f/2.29 to 3.25. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12  # not given in the patent
EPD = 0.79  # no value depends on it

POSITIONS = {  # d2, d11, d22, d24
    1: (1.41, 23.53, 34.0, 0.4948448),
    2: (4.86, 8.52, 45.57, 0.4904977),
    3: (1.05, 1.06, 56.83, 0.4818896),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (-35.3015, 3.57864e-05, -7.50028e-08, 3.57084e-10, -9.77817e-13, 1.98734e-15),
    17: (-67.7657, 1.85843e-05, 3.06965e-08, 2.03862e-12, 0.0, 0.0),
}  # fmt: skip


def rows(d2, d11, d22, d24):
    """Surfaces 1 to 24: radius (0 is flat), thickness, index."""
    return [
        (159.321, 2.58, 1.48748),  # 1
        (-294.64, d2, None),
        (96.008, 2.0, 1.8061),
        (14.055, 5.28, None),
        (-42.847, 4.71, 1.6968),  # 5
        (165.915, 3.61, 1.69895),
        (-37.838, 3.02, None),
        (-14.728, 2.02, 1.8042),
        (-30.252, 0.22, None),
        (468.159, 3.07, 1.72825),  # 10
        (-49.101, d11, None),
        (28.138, 4.71, 1.497),
        (-121.549, 0.22, None),
        (64.515, 4.0, 1.48749),
        (737.958, 7.01, None),  # 15
        (-27.173, 4.93, 1.76802),
        (-109.789, 0.22, None),
        (37.639, 6.74, 1.497),
        (-24.1, 0.21, None),
        (434.67, 1.2, 1.8061),  # 20
        (18.483, 8.03, 1.48749),
        (-40.181, d22, None),
        (0.0, 3.0, 1.48745),
        (0.0, d24, None),  # 24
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
