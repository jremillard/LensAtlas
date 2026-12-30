"""Zoom lens for a video camera, 8 elements, 8 to 48 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 0.4  # no value depends on it

POSITIONS = {  # d5, d7, d9, d16
    1: (2.995, 4.729, 32.896, 20.8672),
    2: (20.373, 14.159, 6.087, 20.8685),
    3: (30.568, 4.611, 5.44, 20.8687),
}

ASPHERES = {  # surface: K, A4, A6, A8
    7: (0.0, -0.00027679, -1.8251e-07, -3.3198e-08),
    16: (0.0, 0.00024571, 1.3684e-06, -1.2825e-10),
}  # fmt: skip


def rows(d5, d7, d9, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (117.2922, 2.0, 1.80518),  # 1
        (39.5555, 8.4705, 1.60311),
        (-195.7503, 0.1298, None),
        (33.861, 4.3713, 1.70154),
        (100.0882, d5, None),  # 5
        (-24.3064, 0.999, 1.60311),
        (9.0958, d7, None),
        (-35.0131, 1.5, 1.84666),
        (-24.6748, d9, None),
        (0.0, 3.1766, None),  # 10
        (22.4068, 4.0113, 1.7495),
        (159.7938, 9.3162, None),
        (-11.7175, 0.705, 1.84666),
        (-86.7995, 0.5702, None),
        (19.5096, 3.9003, 1.60311),  # 15
        (-9.852, d16, None),  # 16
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
