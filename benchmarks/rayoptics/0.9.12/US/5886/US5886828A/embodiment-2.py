"""Zoom lens, embodiment 2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 0.45  # no value depends on it

POSITIONS = {  # d7, d12, d21, d27
    1: (2.89, 57.0, 9.86, 29.99),
    2: (43.12, 16.77, 6.01, 33.85),
    3: (53.89, 6.0, 7.4, 32.46),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    21: (-31.9542974939, -9.110618017821e-06, 7.881080822642e-08, -2.635666603128e-10, 3.838177651254e-13),
}  # fmt: skip


def rows(d7, d12, d21, d27):
    """Surfaces 1 to 27: radius (0 is flat), thickness, index."""
    return [
        (139.597, 3.0, 1.80518),  # 1
        (77.142, 7.97, 1.48),
        (-237.861, 0.1, None),
        (119.703, 4.0, 1.497),
        (1222.79, 0.61, None),  # 5
        (43.018, 5.0, 1.48),
        (59.733, d7, None),
        (-253.273, 0.85, 1.8288),
        (18.547, 6.0, None),
        (-32.892, 3.0, 1.58913),  # 10
        (23.227, 5.5, 1.84666),
        (-397.275, d12, None),
        (0.0, 5.0, None),
        (78.596, 4.0, 1.80518),
        (268.853, 2.74, None),  # 15
        (-23.844, 3.48, 1.66885),
        (53.526, 0.1, None),
        (46.698, 6.5, 1.84666),
        (-259.334, 0.1, None),
        (37.446, 6.5, 1.58918),  # 20
        (-56.621, d21, None),
        (180.833, 0.85, 1.80518),
        (23.684, 0.85, None),
        (26.12, 6.13, 1.48),
        (-35.338, 0.1, None),  # 25
        (25.393, 4.49, 1.48),
        (1996.261, d27, None),  # 27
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
