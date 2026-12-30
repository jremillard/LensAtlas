"""Video lens, 8 elements, 9.28 to 52.5 mm, f/1.97 to 1.64. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.46  # no value depends on it

POSITIONS = {  # d4, d8, d11, d14, d16
    1: (31.561, 2.1, 10.7, 7.0, 7.839983),
    2: (16.404, 17.257, 7.641, 10.059, 7.838849),
    3: (2.0, 31.661, 9.294, 8.406, 7.838636),
}

ASPHERES = {  # surface: K, A4, A6, A8
    6: (-3.2815, 0.00029195, -1.4455e-06, -2.5552e-10),
    10: (-48.511, -2.5784e-05, 8.7098e-09, -7.2676e-10),
}  # fmt: skip


def rows(d4, d8, d11, d14, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (35.336, 1.7, 1.84666),  # 1
        (21.978, 1.9, None),
        (23.754, 5.9, 1.7725),
        (984.659, d4, None),
        (-56.18, 1.1, 1.7725),  # 5
        (9.852, 4.6, None),
        (20.512, 2.0, 1.84666),
        (41.367, d8, None),
        (0.0, 1.7, None),
        (98.838, 2.6, 1.7725),  # 10
        (-41.688, d11, None),
        (57.913, 1.3, 1.84666),
        (14.404, 4.7, 1.713),
        (-23.1, d14, None),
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
