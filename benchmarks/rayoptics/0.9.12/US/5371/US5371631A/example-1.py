"""Zoom lens, 9 elements, 21.003 to 34.99 mm, f/3.5 to 4.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 1.0  # no value depends on it

POSITIONS = {  # d7, d14, d18
    1: (1.0, 11.568, 3.664203),
    2: (1.372, 5.556, 13.583755),
    3: (1.163, 1.0, 26.167186),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, -1.1957e-05, 4.4268e-08, -4.2272e-11),
    14: (0.0, 3.8032e-05, -6.6067e-08, 2.5255e-09),
    16: (0.0, -1.5073e-05, 2.7241e-08, -1.2063e-09),
}  # fmt: skip


def rows(d7, d14, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (59.6804, 1.7, 1.6516),  # 1
        (11.6436, 3.278, None),
        (19.2106, 4.59, 1.69895),
        (-68.7283, 2.558, None),
        (-34.1093, 2.091, 1.7555),  # 5
        (20.9693, 2.703, 1.788),
        (-234.3802, d7, None),
        (113.9786, 1.686, 1.6968),
        (-22.5115, 0.245, None),
        (-15.8817, 1.2, 1.5927),  # 10
        (-36.6614, 1.0, None),
        (0.0, 1.0, None),
        (-391.1775, 3.629, 1.6968),
        (-16.8523, d14, None),
        (-28.2063, 2.433, 1.6583),  # 15
        (-17.3606, 4.141, None),
        (-12.2378, 1.7, 1.6968),
        (-121.9003, d18, None),  # 18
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
