"""Projection zoom lens, 14 elements, 18.5 to 29.64 mm, f/1.5 to 1.99. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12  # not given in the patent
EPD = 0.92  # no value depends on it

POSITIONS = {  # d6, d11, d14, d16, d18, d23
    1: (16.13, 29.7, 2.51, 5.08, 1.96, 0.5),
    2: (4.18, 15.79, 22.43, 4.0, 7.98, 2.31),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-7.52, 1.884e-05, -3.042e-08, 4.141e-11, -3.542e-14, 2.387e-17, -5.701e-21),
    2: (-8.149, 1.867e-05, -3.362e-08, 4.668e-11, -4.293e-14, 4.143e-17, -1.671e-20),
    17: (-1.84, -1.821e-05, -1.084e-08, -8.305e-10, 2.863e-12, 1.062e-14, -2.2e-16),
    18: (0.592, -4.586e-06, -9.462e-09, -3.565e-10, -1.821e-12, 2.926e-14, -1.729e-16),
}  # fmt: skip


def rows(d6, d11, d14, d16, d18, d23):
    """Surfaces 1 to 27: radius (0 is flat), thickness, index."""
    return [
        (-32.388, 3.8, 1.50942),  # 1
        (-36.84, 0.4, None),
        (85.753, 2.0, 1.497),
        (23.295, 12.3, None),
        (-32.277, 1.2, 1.497),  # 5
        (176.971, d6, None),
        (-19221.1, 9.22, 1.834),
        (-29.177, 1.3, 1.84666),
        (-87.595, 0.2, None),
        (70.26, 4.56, 1.84666),  # 10
        (-400.911, d11, None),
        (63.847, 5.67, 1.7725),
        (-41.475, 1.1, 1.7847),
        (-346.683, d14, None),
        (-46.338, 1.0, 1.71736),  # 15
        (53.398, d16, None),
        (-113.884, 4.36, 1.7432),
        (-27.087, d18, None),
        (-27.432, 1.2, 1.69895),
        (33.481, 8.25, 1.497),  # 20
        (-36.343, 0.2, None),
        (99.62, 5.05, 1.80809),
        (-77.605, d23, None),
        (268.025, 5.98, 1.497),
        (-42.479, 5.0, None),  # 25
        (0.0, 28.82, 1.5163),
        (0.0, 6.685, None),  # 27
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
print(json.dumps(out))
