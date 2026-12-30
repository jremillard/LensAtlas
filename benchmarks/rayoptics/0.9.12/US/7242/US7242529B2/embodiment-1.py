"""Zoom lens, 11 elements, 6.49 to 18.5 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 0.32  # no value depends on it

POSITIONS = {  # d7, d12, d15, d22, d28
    1: (0.5, 10.95, 6.08, 3.41, 0.610666),
    2: (5.5, 5.96, 4.02, 5.47, 0.569101),
    3: (9.75, 1.7, 1.96, 7.53, 0.579761),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    14: (-0.71144, -1.2613e-05, 1.007e-07, -1.3841e-08, 0.0, 0.0),
    21: (0.010788, -3.2958e-05, 1.019e-05, -2.2416e-06, 1.1743e-07, 0.0),
    22: (0.64119, 0.0012035, -1.0692e-05, 3.1632e-06, -2.2666e-07, 1.3318e-08),
    23: (1.20237, -0.0018873, -5.1911e-05, 5.541e-06, -6.8991e-07, 1.1048e-08),
    24: (0.021971, -0.0017664, 4.0635e-05, -1.1093e-06, -6.986e-09, -8.5621e-10),
}  # fmt: skip


def rows(d7, d12, d15, d22, d28):
    """Surfaces 1 to 28: radius (0 is flat), thickness, index."""
    return [
        (26.056, 0.6, 1.84666),  # 1
        (9.333, 2.45, None),
        (0.0, 4.775, 1.90366),
        (0.0, 4.775, 1.90366),
        (0.0, 0.2, None),  # 5
        (21.575, 1.93, 1.7725),
        (-21.575, d7, None),
        (-30.65, 0.5, 1.7725),
        (12.757, 0.56, None),
        (-43.74, 0.5, 1.6968),  # 10
        (8.89, 1.11, 1.84666),
        (42.87, d12, None),
        (0.0, 0.65, None),
        (9.33, 1.6, 1.58913),
        (40.542, d15, None),  # 15
        (12.256, 1.53, 1.6968),
        (-93.92, 0.2, None),
        (7.335, 2.19, 1.48749),
        (-30.95, 0.7, 1.84666),
        (8.533, 0.92, None),  # 20
        (10.882, 1.75, 1.5247),
        (10.128, d22, None),
        (-11.511, 3.35, 1.5247),
        (-9.203, 0.25, None),
        (0.0, 1.48, 1.51633),  # 25
        (0.0, 0.6, None),
        (0.0, 0.5, 1.51633),
        (0.0, d28, None),  # 28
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
