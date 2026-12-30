"""Zoom lens, 6 elements, 5.01 to 15 mm, f/2.8 to 3.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 0.25  # no value depends on it

POSITIONS = {  # d3, d7, d8, d12, d14, d16
    1: (0.61, 11.061, 4.658, 1.076, 3.73, 1.001681),
    2: (7.58, 3.944, 2.48, 2.361, 4.72, 1.004268),
    3: (10.811, 0.8, 0.8, 3.319, 5.45, 0.996624),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-1.0, 6.4757e-08, -6.9089e-10, -9.889e-12, -1.5273e-13),
    2: (-1.0, 6.0032e-08, -6.474e-10, -1.0896e-11, -1.4525e-13),
    7: (0.0, -0.00037387, -6.4515e-06, -3.1567e-07, -1.0844e-08),
    9: (0.0, -0.00072871, -1.8543e-05, -3.4509e-07, -8.6695e-09),
    13: (0.0, -0.00025262, -1.2152e-05, 2.0869e-06, -8.9308e-08),
}  # fmt: skip


def rows(d3, d7, d8, d12, d14, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (20.681757, 0.0, 1001.0),  # 1
        (20.681952, 2.9, 1.694),
        (161.088, d3, None),
        (73.4, 0.75, 1.7725),
        (4.35, 2.86, None),  # 5
        (-19.55, 3.1, 1.7225),
        (-11.213, d7, None),
        (0.0, d8, None),
        (5.271, 2.94, 1.58913),
        (-22.356, 0.25, None),  # 10
        (9.604, 0.7, 1.84666),
        (4.188, d12, None),
        (7.579, 3.96, 1.56384),
        (47.732, d14, None),
        (0.0, 2.88, 1.51633),  # 15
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
