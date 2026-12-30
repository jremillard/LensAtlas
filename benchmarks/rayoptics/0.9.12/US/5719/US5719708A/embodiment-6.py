"""Zoom lens, 12 elements, 7.526 to 59.17 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 12
EPD = 0.38  # no value depends on it

POSITIONS = {  # d5, d11, d15, d22
    1: (2.0, 35.6544, 9.2255, 11.637723),
    2: (21.054, 16.3279, 6.723, 14.410618),
    3: (34.1201, 2.0, 9.5306, 12.866513),
}

ASPHERES = {  # surface: K, A4, A6, A8
    7: (0.0, -3.7821e-05, -4.4922e-07, -3.8608e-09),
    13: (0.0, -2.9497e-05, -1.0035e-07, 2.5707e-10),
    16: (0.0, -7.0324e-05, -4.1355e-08, -4.7526e-10),
}  # fmt: skip


def rows(d5, d11, d15, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (63.946, 1.8, 1.81265),  # 1
        (40.2088, 6.2, 1.57098),
        (-379.9415, 0.1, None),
        (36.8445, 4.5, 1.49845),
        (100.79, d5, None),  # 5
        (-114.4474, 1.0, 1.65425),
        (9.7882, 4.5, None),
        (-17.8771, 1.0, 1.62032),
        (685.7622, 0.2, None),
        (30.7715, 2.2008, 1.81265),  # 10
        (-186.6553, d11, None),
        (0.0, 1.1, None),
        (14.6941, 4.1362, 1.6052),
        (-58.0487, 0.8, 1.64419),
        (45.116, d15, None),  # 15
        (32.1294, 2.6459, 1.69979),
        (725.1398, 0.1, None),
        (20.6521, 1.0, 1.74706),
        (10.5018, 4.4745, 1.62032),
        (-34.9547, 0.1, None),  # 20
        (17.9454, 1.6976, 1.61686),
        (9.4582, d22, None),  # 22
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
