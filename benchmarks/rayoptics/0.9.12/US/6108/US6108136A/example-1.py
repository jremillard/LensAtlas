"""Zoom lens, 11 elements, 29.0991 to 130.9896 mm, f/4.16 to 7.616. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d7, d12, d16, d20
    1: (31.05, 25.55, 1.0, 7.1325, 38.388936),
    2: (15.8386, 8.9689, 2.7397, 5.287, 69.584889),
    3: (11.7, 1.5542, 5.4679, 2.165, 107.036371),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, 2.8253e-06, -7.7143e-09, 2.7483e-12, -4.9169e-16, 0.0),
    3: (0.0, -1.9662e-06, 1.318e-08, -1.7285e-11, 1.2484e-14, 0.0),
    18: (0.0, 3.0957e-05, 1.675e-07, -9.5265e-10, 1.2912e-11, -1.9623e-15),
}  # fmt: skip


def rows(d4, d7, d12, d16, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (110.7772, 6.3, 1.6398),  # 1
        (-274.3206, 0.1, None),
        (-515.1231, 1.7, 1.7725),
        (25.3119, d4, None),
        (25.1865, 8.15, 1.6727),  # 5
        (-81.6447, 1.7, 1.788),
        (25.3353, d7, None),
        (27.8579, 1.5, 1.84666),
        (14.8976, 6.5, 1.72916),
        (547.9666, 0.15, None),  # 10
        (20.1083, 4.7, 1.497),
        (-116.0099, d12, None),
        (0.0, 1.1, None),
        (-78.1299, 3.5, 1.84666),
        (-13.7842, 1.44, 1.801),  # 15
        (28.5044, d16, None),
        (119.3379, 1.5, 1.7725),
        (179.4146, 0.15, None),
        (17.3375, 1.6, 1.48749),
        (20.2679, d20, None),  # 20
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
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
