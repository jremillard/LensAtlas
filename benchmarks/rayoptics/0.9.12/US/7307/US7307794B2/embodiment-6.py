"""Zoom lens, 12 elements, 18.6 to 53 mm, f/3.6 to 5.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.93  # no value depends on it

POSITIONS = {  # d7, d12, d15, d20
    1: (25.39, 3.7, 15.4, 38.138487),
    2: (2.5, 16.9, 2.2, 60.99716),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, -3.1101e-05, -6.1203e-08, 5.0434e-11, -5.7061e-13),
}  # fmt: skip


def rows(d7, d12, d15, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (58.371, 1.3, 1.62299),  # 1
        (17.392, 8.63, None),
        (95.918, 1.2, 1.62299),
        (24.643, 0.15, 1.52972),
        (19.324, 2.5, None),  # 5
        (34.368, 2.79, 1.84666),
        (66.576, d7, None),
        (112.115, 2.49, 1.51742),
        (-39.999, 0.1, None),
        (20.29, 3.9, 1.48749),  # 10
        (-33.635, 1.0, 1.84666),
        (-109.808, d12, None),
        (-43.692, 2.0, 1.84666),
        (-17.366, 1.0, 1.7432),
        (39.082, d15, None),  # 15
        (128.598, 2.96, 1.60311),
        (-28.314, 0.1, None),
        (-970.537, 4.56, 1.53172),
        (-14.777, 1.0, 1.80518),
        (-34.986, d20, None),  # 20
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
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
print(json.dumps(out))
