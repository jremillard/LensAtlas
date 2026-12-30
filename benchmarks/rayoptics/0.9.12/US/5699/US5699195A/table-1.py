"""Projection lens for a liquid crystal projector, 6 elements, 157 to 163.2 mm, F/6.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d4
    1: (2.43829, 5.56399),
    2: (2.08678, 5.36378),
    3: (1.45648, 4.96682),
    4: (1.08208, 4.6731),
    5: (0.65608, 4.34316),
    6: (0.52613, 4.23455),
    7: (0.53906, 4.18582),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    12: (-0.796023, 2.91669e-08, 1.6981e-12, -1.97023e-17, 2.27359e-21),
}  # fmt: skip


def rows(d2, d4):
    """Surfaces 1 to 12: radius (0 is flat), thickness, index."""
    return [
        (38.0, 6.902461, 1.744),  # 1
        (228.6, d2, None),
        (417.45, 2.0, 1.744),
        (35.49, d4, None),
        (0.0, 0.16769, None),  # 5
        (91.6, 3.181673, 1.7552),
        (378.06, 1.322511, None),
        (-99.8, 2.920215, 1.7552),
        (72.58, 15.165019, 1.65844),
        (-73.33, 138.0, None),  # 10
        (0.0, 2.0, 1.491),
        (-76.33914, 27.0, None),  # 12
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
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
table = rows(*POSITIONS[5])
lens = build(table)
out["f_5"] = focal_length(lens)
table = rows(*POSITIONS[6])
lens = build(table)
out["f_6"] = focal_length(lens)
table = rows(*POSITIONS[7])
lens = build(table)
out["f_7"] = focal_length(lens)
print(json.dumps(out))
