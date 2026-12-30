"""Zoom lens, 10 elements, 28.9 to 68.25 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d20
    1: (36.73, 39.255343),
    2: (15.0, 50.942068),
    3: (0.8, 68.974415),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    19: (-4.02375, -8.33622e-08, 1.78174e-09, 1.71693e-10, -7.93662e-14, -9.55653e-14),
    20: (-3.02216, 7.23038e-07, 3.88756e-08, 3.23266e-10, -2.32983e-13, -6.93752e-14),
}  # fmt: skip


def rows(d8, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (50.447, 5.5, 1.65844),  # 1
        (313.607, 0.2, None),
        (135.143, 1.5, 1.834),
        (23.073, 6.6, None),
        (-5389.69, 1.4, 1.7725),  # 5
        (32.778, 4.74, None),
        (36.079, 4.0, 1.80518),
        (163.152, d8, None),
        (31.24, 3.4, 1.6968),
        (222.371, 2.3, None),  # 10
        (25.845, 3.4, 1.60311),
        (51.872, 0.2, None),
        (22.204, 3.4, 1.60311),
        (35.317, 1.0, None),
        (148.101, 4.0, 1.84666),  # 15
        (17.158, 3.0, None),
        (-96.983, 1.0, 1.834),
        (177.227, 0.2, None),
        (35.328, 3.0, 1.60717),
        (-34.737, d20, None),  # 20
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
