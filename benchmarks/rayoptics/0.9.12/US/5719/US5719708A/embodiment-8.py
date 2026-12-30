"""Zoom lens, 13 elements, 8.499 to 50.996 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 12
EPD = 0.42  # no value depends on it

POSITIONS = {  # d5, d11, d15, d24
    1: (2.0, 24.297, 8.0125, 10.078508),
    2: (11.7826, 6.0932, 3.9138, 14.93846),
    3: (34.2599, 2.0, 6.7193, 9.850725),
}

ASPHERES = {  # surface: K, A4, A6, A8
    13: (0.0, -3.5835e-05, -1.271e-07, -7.9115e-10),
    16: (0.0, -0.00012087, -5.2495e-08, -3.1805e-10),
}  # fmt: skip


def rows(d5, d11, d15, d24):
    """Surfaces 1 to 24: radius (0 is flat), thickness, index."""
    return [
        (65.6553, 1.6, 1.81265),  # 1
        (41.07, 7.0, 1.57098),
        (-1277.3716, 0.1, None),
        (36.5344, 4.5, 1.49845),
        (125.193, d5, None),  # 5
        (-793.4739, 1.0, 1.64254),
        (10.4763, 3.802, None),
        (-22.3664, 1.0, 1.62032),
        (42.0247, 0.2, None),
        (21.8558, 2.0, 1.85501),  # 10
        (97.0316, d11, None),
        (0.0, 1.0, None),
        (14.0128, 3.3405, 1.65425),
        (-44.3413, 0.8, 1.64419),
        (38.3026, d15, None),  # 15
        (48.4359, 2.0, 1.69979),
        (48235.7467, 0.1, None),
        (23.3756, 1.0, 1.74706),
        (10.6871, 4.8, 1.62032),
        (-24.8252, 0.1, None),  # 20
        (69.4731, 2.0524, 1.69979),
        (-66.3076, 0.1, None),
        (20.302, 1.4, 1.60718),
        (8.6006, d24, None),  # 24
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
