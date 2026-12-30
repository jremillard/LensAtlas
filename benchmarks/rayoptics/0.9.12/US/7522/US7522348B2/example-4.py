"""Zoom projection lens, 11 elements, 0.996 to 1.196 mm, f/1.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13  # not given in the patent
EPD = 0.05  # no value depends on it

POSITIONS = {  # d4, d8, d12, d17, d19, d23
    1: (0.962, 0.789, 0.181, 0.122, 0.011, -0.008025933),
    2: (0.826, 0.625, 0.482, 0.12, 0.011, -0.009581358),
    3: (0.715, 0.476, 0.77, 0.093, 0.011, -0.01238933),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    3: (-3.8879369, 0.053877776, -0.28640881, -0.14059855, 1.2757781, -1.0470261, 0.0071822822, -0.10928494, 0.35055314),
    4: (-1.753787, 0.098741174, -0.9982375, 1.3718067, -0.41445488, -0.12740256, 0.029208377, -0.65345847, 0.66518209),
    18: (-1.5061858, 0.0, 0.051671237, -0.099309339, 0.10060856, 0.038960305, -0.02867638, 0.013189145, 0.0087113197),
    19: (0.9415364, 0.0, 0.10215868, -0.020234633, -0.014358487, 0.12342509, -0.054236291, 0.046812977, -0.0053168623),
}  # fmt: skip


def rows(d4, d8, d12, d17, d19, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (6.653, 0.079, 1.62041),  # 1
        (1.039, 0.285, None),
        (0.909, 0.122, 1.53159),
        (0.64, d4, None),
        (4.502, 0.184, 1.834),  # 5
        (-9.588, 0.011, None),
        (4.124, 0.192, 1.7859),
        (-7.178, d8, None),
        (-9.193, 0.058, 1.84666),
        (6.307, 0.36, None),  # 10
        (3.74, 0.167, 1.6968),
        (-3.399, d12, None),
        (2.361, 0.053, 1.58913),
        (1.28, 0.227, None),
        (-0.984, 0.058, 1.69895),  # 15
        (1.921, 0.346, 1.62041),
        (-1.663, d17, None),
        (8.487, 0.248, 1.53159),
        (-2.749, d19, None),
        (3.856, 0.371, 1.62041),  # 20
        (-1.936, 0.643, None),
        (0.0, 1.391, 1.51633),
        (0.0, d23, None),  # 23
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
