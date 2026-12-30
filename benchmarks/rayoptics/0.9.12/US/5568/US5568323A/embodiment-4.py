"""Zoom lens, 16 elements, 29 to 68 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 18
EPD = 1.0  # no value depends on it

POSITIONS = {  # d9, d17, d23, d29
    1: (46.14, 2.07, 15.33, 39.751787),
    2: (14.01, 13.22, 7.91, 47.160729),
    3: (2.99, 22.45, 1.9, 53.169791),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (-0.1, 2.4797e-06, 4.0385e-10, 1.4228e-12, -1.6641e-16),
}  # fmt: skip


def rows(d9, d17, d23, d29):
    """Surfaces 1 to 29: radius (0 is flat), thickness, index."""
    return [
        (946.38, 2.1, 1.76182),  # 1
        (-2025.124, 0.2, None),
        (214.692, 2.0, 1.7725),
        (31.143, 0.13, 1.5201),
        (28.252, 9.9, None),  # 5
        (372.981, 2.0, 1.72916),
        (56.775, 0.2, None),
        (44.072, 5.1, 1.84666),
        (109.751, d9, None),
        (885.049, 6.0, 1.7725),  # 10
        (-37.012, 1.5, 1.68893),
        (-221.807, 0.2, None),
        (37.338, 1.7, 1.80518),
        (23.961, 8.1, 1.48749),
        (131.953, 0.7, None),  # 15
        (44.859, 4.8, 1.7725),
        (349.468, d17, None),
        (0.0, 1.53, None),
        (-3313.133, 3.3, 1.84666),
        (-41.282, 1.5, 1.7432),  # 20
        (64.841, 3.2, None),
        (-35.818, 1.6, 1.8061),
        (-58.767, d23, None),
        (-118.103, 4.7, 1.5924),
        (-27.071, 0.1, None),  # 25
        (61.274, 5.0, 1.5924),
        (-96.714, 2.5, None),
        (-28.769, 1.5, 1.76182),
        (-98.46, d29, None),  # 29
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
