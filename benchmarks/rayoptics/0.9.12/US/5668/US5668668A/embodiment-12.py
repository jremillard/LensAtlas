"""Zoom lens, 10 elements, 36 to 68 mm, f/3.61 to 4.61. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d11, d18, d20
    1: (33.08385, 12.42458, 3.92552, 39.884256),
    2: (15.55442, 16.2387, 17.64084, 39.884272),
    3: (3.82044, 10.62519, 34.98832, 39.88434),
}

ASPHERES = {  # surface: K, A4, A6, A8
    19: (0.0, 3.1795e-06, 2.0784e-09, -3.4864e-12),
}  # fmt: skip


def rows(d6, d11, d18, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (46.4394, 1.9813, 1.57309),  # 1
        (21.3054, 10.4895, None),
        (-321.3854, 1.3986, 1.72),
        (48.7004, 0.5827, None),
        (31.3413, 4.1958, 1.79504),  # 5
        (71.2763, d6, None),
        (41.3074, 4.662, 1.6228),
        (-60.0, 1.1655, 1.67163),
        (-329.9649, 1.1655, None),
        (25.0017, 1.1655, 1.80454),  # 10
        (21.3604, d11, None),
        (0.0, 0.5, None),
        (18.1079, 4.662, 1.64),
        (62.6501, 1.7483, None),
        (-88.436, 7.0, 1.7495),  # 15
        (19.517, 2.331, None),
        (65.4577, 4.0, 1.77279),
        (-46.2966, d18, None),
        (174.5061, 3.0, 1.64),
        (-1067.7624, d20, None),  # 20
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
