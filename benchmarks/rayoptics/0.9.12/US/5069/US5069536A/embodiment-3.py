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
    1: (3.28, 14.578, 5.901403),
    2: (11.399, 6.459, 20.950678),
    3: (17.323, 0.535, 40.712407),
}

ASPHERES = {  # surface: K, A4, A6, A8
    10: (0.0, 0.00010932, 7.259e-07, 6.7912e-09),
}  # fmt: skip


def rows(d3, d14, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (20.366, 1.7, 1.80518),  # 1
        (16.15, 3.5, 1.72916),
        (23.006, d3, None),
        (-26.903, 1.03, 1.58362),
        (94.583, 0.26, None),  # 5
        (34.807, 2.0, 1.80518),
        (-118.996, 1.0, None),
        (0.0, 1.0, None),
        (2301.331, 1.76, 1.49216),
        (-17.075, 1.48, None),  # 10
        (-12.348, 1.04, 1.64769),
        (70.782, 1.06, None),
        (177.846, 3.4, 1.6779),
        (-12.263, d14, None),
        (-25.653, 3.02, 1.5927),  # 15
        (-17.85, 3.0, None),
        (-18.675, 1.48, 1.72916),
        (-10985.969, d18, None),  # 18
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
