"""Zoom lens, 10 elements, 36 to 102.003 mm, f/2.6 to 5.83. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d18
    1: (20.328, 7.132469),
    2: (11.531, 13.29064),
    3: (0.8, 34.57729),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (-0.67425, -9.29273e-06, -3.79749e-08, -1.7872e-10, 2.98811e-13),
    16: (-0.157338, 1.46643e-05, 1.84902e-07, -1.54313e-09, 1.04331e-11),
}  # fmt: skip


def rows(d4, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (-61.621, 1.2, 1.835),  # 1
        (31.535, 0.917, None),
        (33.436, 3.678, 1.84666),
        (157.237, d4, None),
        (20.207, 6.041, 1.60342),  # 5
        (-237.2, 0.1, None),
        (23.182, 5.082, 1.56732),
        (-264.322, 0.502, None),
        (-77.694, 0.8, 1.84666),
        (16.218, 4.193, 1.48749),  # 10
        (-56.061, 1.0, None),
        (0.0, 11.415, None),
        (145.779, 7.047, 1.69895),
        (-11.73, 1.0, 1.835),
        (-58.891, 4.191, None),  # 15
        (-13.297, 1.2, 1.755),
        (-10497.704, 3.051, 1.84666),
        (-61.397, d18, None),  # 18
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
