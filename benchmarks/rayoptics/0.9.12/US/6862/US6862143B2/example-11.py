"""Zoom lens, 8 elements, 5.64 to 16.51 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.28  # no value depends on it

POSITIONS = {  # d4, d11, d14, d16
    1: (18.32, 3.11, 4.42, 1.188269),
    2: (6.1, 9.75, 4.42, 1.18183),
    3: (2.69, 18.27, 2.54, 1.168294),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-2.28361, 0.0012316, -2.40093e-05, 8.92996e-07, -2.78071e-08, 3.81774e-10),
    6: (-0.127107, -0.000262331, -8.61678e-06, 1.99209e-07, -3.78975e-08, 0.0),
}  # fmt: skip


def rows(d4, d11, d14, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (156.481, 1.3, 1.80238),  # 1
        (5.435, 1.83, None),
        (9.697, 2.2, 1.84666),
        (34.098, d4, None),
        (0.0, 0.8, None),  # 5
        (4.588, 2.0, 1.7433),
        (13.399, 0.6, 1.69895),
        (3.929, 0.66, None),
        (11.757, 0.6, 1.84666),
        (7.899, 1.7, 1.60311),  # 10
        (-20.079, d11, None),
        (25.476, 0.5, 1.60342),
        (24.901, 1.6, 1.497),
        (-25.962, d14, None),
        (0.0, 2.8, 1.51633),  # 15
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
