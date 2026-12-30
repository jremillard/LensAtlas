"""Zoom lens, 11 elements, 4.3 to 46.1 mm, f/2.8 to 3.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.22  # no value depends on it

POSITIONS = {  # d5, d11, d12, d19, d21
    1: (0.52, 12.68, 11.03, 1.28, 3.74),
    2: (11.3, 1.5, 5.21, 3.77, 7.06),
    3: (20.87, 1.5, 0.8, 13.25, 2.0),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    10: (0.0, 0.00023769, -1.88394e-06, 6.44842e-08, 3.84823e-11),
    13: (0.0, -0.000103572, 4.50736e-06, -6.15535e-08, 1.98305e-09),
    14: (0.0, 0.000212683, 6.83635e-06, 9.9251e-08, 9.64797e-10),
    20: (0.0, 0.00029427, -2.25339e-05, 2.47146e-06, -6.19183e-08),
    21: (0.0, 0.000378458, -3.37157e-05, 3.42643e-06, -8.55046e-08),
}  # fmt: skip


def rows(d5, d11, d12, d19, d21):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (38.642, 1.2, 1.84666),  # 1
        (22.802, 5.27, 1.48749),
        (149.923, 0.5, None),
        (24.507, 3.75, 1.816),
        (77.798, d5, None),  # 5
        (59.073, 1.0, 1.883),
        (6.314, 3.63, None),
        (-22.442, 0.9, 1.58913),
        (10.5, 1.35, None),
        (24.01, 2.27, 1.84666),  # 10
        (-34.261, d11, None),
        (0.0, d12, None),
        (7.04, 2.35, 1.58913),
        (16.335, 0.57, None),
        (13.98, 3.17, 1.84666),  # 15
        (6.427, 5.3, 1.497),
        (-9.694, 1.47, None),
        (-5.411, 0.9, 1.801),
        (-8.902, d19, None),
        (14.75, 2.51, 1.497),  # 20
        (-32.761, d21, None),
        (0.0, 0.85, 1.54771),
        (0.0, 0.5, None),
        (0.0, 0.5, 1.51633),
        (0.0, 0.59, None),  # 25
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
