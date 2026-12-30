"""Zoom lens, 6 elements, 5.8 to 17.4 mm, f/2.7 to 5.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.29  # no value depends on it

POSITIONS = {  # d4, d10, d12, d14
    1: (15.04, 3.2, 2.4, 0.000139),
    2: (7.18, 6.92, 2.27, 0.000708),
    3: (1.78, 14.19, 2.02, 0.012212),
}

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, -0.00035482, 8.7922e-06, 1.3e-07),
    4: (0.0, -0.00056988, 1.2255e-05, -7.2152e-08),
    6: (0.0, -0.00055966, -5.1644e-06, 6.3694e-07),
    7: (0.0, 0.00033682, -1.3588e-05, 1.8616e-06),
}  # fmt: skip


def rows(d4, d10, d12, d14):
    """Surfaces 1 to 14: radius (0 is flat), thickness, index."""
    return [
        (1070.671, 0.7, 1.883),  # 1
        (7.32, 1.5, None),
        (15.066, 1.8, 1.84666),
        (209.571, d4, None),
        (0.0, 0.5, None),  # 5
        (6.208, 1.8, 1.58913),
        (-16.525, 0.2, None),
        (9.199, 1.8, 1.834),
        (48.765, 1.8, 1.84666),
        (3.565, d10, None),  # 10
        (16.66, 1.9, 1.6516),
        (-15.068, d12, None),
        (0.0, 2.0, 1.51633),
        (0.0, d14, None),  # 14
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
