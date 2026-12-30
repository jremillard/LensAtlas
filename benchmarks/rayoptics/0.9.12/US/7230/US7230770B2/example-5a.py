"""Projection lens for flat display panels, wide angle. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 0.57  # no value depends on it
DISTANCE = 1030.09  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.744, -6.487848e-06, 5.692129e-09, -9.02904e-13, -2.78973e-15, 1.96219e-18, -4.460521e-22),
    2: (-0.8809, -4.916666e-06, -1.933047e-09, 1.627059e-11, 6.612435e-15, -4.638377e-17, 2.784981e-20),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (57.4987, 5.0, 1.491738),  # 1
    (21.2987, 31.9683, None),
    (-115.7431, 2.4, 1.602999),
    (26.9381, 35.74898, None),
    (62.8213, 6.0, 1.72047),  # 5
    (-160.5358, 22.0, None),
    (0.0, 17.28601, None),
    (0.0, 1.79865, None),
    (0.0, 10.0, None),
    (-118.9178, 7.0, 1.496998),  # 10
    (-19.5721, 1.4, 1.834803),
    (-53.8513, 10.16336, None),
    (197.4438, 6.08204, 1.496998),
    (-45.2466, 0.3, None),
    (206.2564, 1.8, 1.7725),  # 15
    (36.4127, 8.03756, 1.496998),
    (-76.5915, 0.3, None),
    (42.4284, 5.8, 1.496998),
    (-349.1355, 3.0, None),
    (0.0, 27.0, 1.516328),  # 20
    (0.0, 4.24, 1.92286),
    (0.0, 20.0, 1.84666),
    (0.0, 0.25, 1.541),
    (0.0, 0.1, None),
    (0.0, 0.5, 1.835),  # 25
    (0.0, 0.44, 1.58547),
    (0.0, 2.0, None),
    (0.0, 1.1, 1.516328),
    (0.0, 0.00328, None),  # 29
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
out["image"] = focus(lens)
out["magnification"] = magnification(lens)
print(json.dumps(out))
