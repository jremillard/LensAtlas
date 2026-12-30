"""Zoom lens, 9 elements, 35 to 70 mm, f/3.8 to 6.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d14, d18
    1: (2.949, 12.798, 6.201349),
    2: (9.978, 5.769, 20.197695),
    3: (15.108, 0.639, 38.585899),
}

ASPHERES = {  # surface: K, A4, A6, A8
    6: (0.0, -6.2216e-05, -2.5699e-08, -8.8869e-09),
    11: (0.0, -1.1551e-05, -7.6535e-07, 2.2557e-08),
}  # fmt: skip


def rows(d3, d14, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (18.703, 1.7, 1.84666),  # 1
        (14.65, 3.5, 1.72916),
        (21.51, d3, None),
        (-35.261, 1.01, 1.7725),
        (328.761, 0.67, None),  # 5
        (35.471, 2.32, 1.58362),
        (-279.914, 1.0, None),
        (0.0, 1.0, None),
        (293.395, 1.95, 1.65844),
        (-17.953, 1.48, None),  # 10
        (-13.28, 1.0, 1.58362),
        (34.499, 0.5, None),
        (70.27, 4.04, 1.68578),
        (-14.048, d14, None),
        (-19.01, 2.99, 1.5927),  # 15
        (-15.143, 3.3, None),
        (-17.505, 1.49, 1.72),
        (-1019.318, d18, None),  # 18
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
