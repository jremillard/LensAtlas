"""Zoom lens, 6 elements, 3.8 to 13.8 mm, f/2.5 to 5.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.19  # no value depends on it

POSITIONS = {  # d4, d10, d14
    1: (16.93, 4.3, 0.02425735),
    2: (5.79, 12.2, 0.03538412),
    3: (2.78, 20.0, 0.06569063),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    1: (-2.5605, 0.00035296, 0.0012854, -0.00038582, -1.777e-05, 2.6062e-05, -4.9102e-06, 3.9405e-07, -1.2011e-08),
    2: (-2.8708, -0.0001075, 0.0047249, -0.00088856, -9.2004e-06, 2.314e-05, 1.4295e-07, -6.4772e-07, 5.3449e-08),
    9: (-6.1774, 0.0, 0.0024769, 0.0, -0.00010601, 0.0, 1.4997e-06, 0.0, -3.3937e-07),
    10: (-1.4707, 0.0, 0.0022884, 0.0, 7.3491e-05, 0.0, -8.3428e-08, 0.0, -2.4361e-07),
    11: (-0.25923, 0.001144, 0.00054594, -8.3878e-05, 7.3456e-05, 3.3985e-07, -7.9254e-07, -3.9032e-08, 3.7778e-08),
    12: (-1.14727, 0.0027941, 0.00012056, 0.00028572, 3.2841e-06, -6.2274e-07, 2.1747e-06, 5.6464e-08, -3.0051e-09),
}  # fmt: skip


def rows(d4, d10, d14):
    """Surfaces 1 to 14: radius (0 is flat), thickness, index."""
    return [
        (0.0, 1.5, 1.75512),  # 1
        (4.8999, 3.49, None),
        (9.1536, 2.5, 1.92286),
        (13.5419, d4, None),
        (0.0, 0.4, None),  # 5
        (5.7991, 4.0, 1.713),
        (-17.8297, 0.7, 1.84666),
        (8.1732, 0.1, None),
        (6.5615, 1.88, 1.68893),
        (14.8262, d10, None),  # 10
        (15.4501, 2.0, 1.58913),
        (-25.0078, 3.35, None),
        (0.0, 1.0, 1.5168),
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, *terms],  # starts with r^1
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
