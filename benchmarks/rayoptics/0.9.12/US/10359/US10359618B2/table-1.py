"""Objective for a stereo laparoscope, visible and near infrared, 10 elements, 1.44 mm, f/2.219. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 0.072  # no value depends on it
DISTANCE = 49.8949  # of the object

ASPHERES = {  # surface: K, A4, A6, A8
    2: (0.0, -0.0311053, -0.0194017, 0.0013548),
    3: (0.0, -0.00635979, 0.002552, 0.00770975),
    12: (0.0, 0.000152703, -6.39236e-05, 0.000426605),
    15: (0.0, 0.0324254, 0.0044179, 0.00131113),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (4.0634, 0.4838, 1.755),  # 1
    (1.2729307, 0.8228, None),
    (-8.3100631, 1.8347, 1.84666),
    (-4.1293, 0.3992, 1.456),
    (2.8416, 0.3819, None),  # 5
    (0.0, 0.1498, None),
    (2.5557, 1.5536, 1.52855),
    (-1.4512, 0.3992, 1.64049),
    (-3.065, 0.1468, None),
    (3.0872, 1.8073, 1.456),  # 10
    (-1.8957, 0.3992, 1.65412),
    (3.9052801, 0.1497, None),
    (2.1566, 1.9418, 1.52855),
    (-2.9937, 0.3992, 1.755),
    (-6.5717077, 0.2996, None),  # 15
    (2.1584, 1.3306, 1.618),
    (3.1138, 0.4737, None),  # 17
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


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["magnification"] = magnification(lens)
lens = build(ROWS)
out["bfl"] = focus(lens)
print(json.dumps(out))
