"""Zoom lens, 18 elements, 18.598 to 193.907 mm, f/3.6 to 5.77. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 0.93  # no value depends on it

POSITIONS = {  # d5, d14, d22, d32, d34
    1: (2.387, 24.214, 8.147, 34.413, 2.10518),
    2: (29.293, 10.021, 2.991, 61.771, 2.09567),
    3: (53.974, 1.0, 1.6, 76.124, 2.08959),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (-1.0, 1.9457e-05, -4.86659e-08, 1.82542e-10, -2.80721e-13),
    16: (-1.0, 2.94083e-06, -1.50163e-07, 2.52438e-09, -1.45167e-11),
    23: (-1.0, -2.42694e-05, 6.53243e-08, -5.0505e-10, 1.50844e-12),
}  # fmt: skip


def rows(d5, d14, d22, d32, d34):
    """Surfaces 1 to 34: radius (0 is flat), thickness, index."""
    return [
        (116.292, 1.3, 1.84666),  # 1
        (66.116, 7.41, 1.497),
        (-737.336, 0.1, None),
        (58.421, 5.47, 1.72916),
        (171.519, d5, None),  # 5
        (191.658, 0.02, 1.5361),
        (92.634, 1.0, 1.835),
        (14.069, 6.6, None),
        (-31.652, 1.0, 1.8042),
        (40.913, 0.1, None),  # 10
        (30.882, 5.08, 1.84666),
        (-30.882, 1.64, None),
        (-19.594, 1.0, 1.7725),
        (-63.415, d14, None),
        (0.0, 0.6, None),  # 15
        (42.742, 0.2, 1.5361),
        (55.95, 3.14, 1.497),
        (-67.808, 0.1, None),
        (23.237, 4.87, 1.48749),
        (-36.957, 0.6, None),  # 20
        (-33.264, 1.0, 1.834),
        (73.583, d22, None),
        (35.984, 0.2, 1.5361),
        (50.645, 3.88, 1.58267),
        (-37.235, 0.1, None),  # 25
        (59.72, 2.76, 1.58267),
        (-195.429, 1.04, None),
        (-194.587, 1.0, 1.834),
        (23.289, 1.5, None),
        (104.381, 1.0, 1.7552),  # 30
        (31.057, 4.56, 1.54814),
        (-38.977, d32, None),
        (4.0, 1.5168, None),
        (0.0, d34, None),  # 34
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
