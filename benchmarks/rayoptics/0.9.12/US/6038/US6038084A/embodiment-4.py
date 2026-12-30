"""Zoom lens, 14 elements, 4.1 to 27.5 mm, f/2.87. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 0.2  # no value depends on it

POSITIONS = {  # d9, d10, d16, d21, d27, d29
    1: (13.751, 14.112, 1.145, 1.9, 0.5, 1.334257),
    2: (3.63, 3.221, 1.202, 0.6, 8.876, 1.459202),
    3: (0.1, 0.1, 1.539, 0.1, 27.194, 2.245447),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.0, 4.8009e-05, -7.444e-07, 1.5143e-08, -1.7749e-10, 1.742e-12),
    5: (0.0, 0.00011623, 2.8904e-06, -6.456e-08, 3.5226e-10, 0.0),
    22: (0.0, -0.0007262, 4.9589e-06, -2.7755e-08, -2.5643e-09, 0.0),
}  # fmt: skip


def rows(d9, d10, d16, d21, d27, d29):
    """Surfaces 1 to 29: radius (0 is flat), thickness, index."""
    return [
        (14.797, 0.6, 1.78268),  # 1
        (9.566, 3.472, None),
        (16.781, 3.47, 1.85),
        (308.95, 0.397, None),
        (-45.223, 0.6, 1.48749),  # 5
        (6.978, 5.056, None),
        (-9.845, 0.6, 1.48749),
        (23.45, 1.133, 1.7985),
        (-139.104, d9, None),
        (0.0, d10, None),  # 10
        (10.581, 1.0, 1.84875),
        (8.286, 2.625, 1.67616),
        (-104.241, 0.135, None),
        (9.322, 1.786, 1.48749),
        (59.599, 0.15, None),  # 15
        (0.0, d16, None),
        (202.555, 1.268, 1.48943),
        (-13.102, 0.6, 1.8484),
        (70.775, 0.685, None),
        (-18.69, 0.6, 1.84852),  # 20
        (18.364, d21, None),
        (9.94, 2.022, 1.48749),
        (-12.666, 2.2, None),
        (86.8, 1.132, 1.741),
        (-17.065, 0.633, None),  # 25
        (-8.788, 0.6, 1.84888),
        (-14.767, d27, None),
        (0.0, 3.7, 1.5168),
        (0.0, d29, None),  # 29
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
