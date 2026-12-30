"""Video lens, 8 elements, 9.25 to 52.5 mm, f/1.91 to 1.43. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.46  # no value depends on it

POSITIONS = {  # d4, d8, d11, d14, d16
    1: (34.494, 2.4, 11.7, 7.0, 7.150269),
    2: (17.801, 19.092, 9.738, 8.962, 7.153058),
    3: (2.0, 34.894, 11.543, 7.157, 7.153329),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    8: (0.0, -0.00010254, 2.4243e-06, -1.423e-07, 3.1347e-09, -2.6838e-11),
    10: (0.0, -2.6565e-05, 4.6836e-07, -9.938e-09, 8.184e-11, -2.0819e-13),
}  # fmt: skip


def rows(d4, d8, d11, d14, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (38.743, 1.7, 1.84666),  # 1
        (23.197, 1.4, None),
        (24.527, 5.8, 1.7725),
        (575.688, d4, None),
        (-123.03, 1.1, 1.7725),  # 5
        (9.653, 2.7, None),
        (26.736, 3.1, 1.84666),
        (88.694, d8, None),
        (0.0, 1.9, None),
        (82.697, 2.8, 1.7725),  # 10
        (-47.329, d11, None),
        (30.916, 1.5, 1.84666),
        (12.226, 5.4, 1.713),
        (-32.499, d14, None),
        (0.0, 6.0, 1.5168),  # 15
        (0.0, d16, None),  # 16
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
