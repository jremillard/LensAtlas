"""Zoom lens, 8 elements, 27.8 to 106.8 mm, f/4.6 to 10.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d12, d16
    1: (2.5368, 12.6892, 6.127612),
    2: (8.951, 5.5244, 25.795618),
    3: (13.0853, 1.001, 62.935793),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    12: (-0.0732, 8.8528e-05, 6.4277e-07, -1.7012e-08, 1.6039e-10),
    13: (3.2591, 0.00010705, 4.8272e-07, -1.8945e-10, 6.0176e-11),
}  # fmt: skip


def rows(d4, d12, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (-37.2683, 1.5051, 1.84666),  # 1
        (-82.5096, 0.2059, None),
        (22.439, 2.8063, 1.51823),
        (-53.7689, d4, None),
        (-14.1245, 1.2479, 1.816),  # 5
        (17.3979, 0.2316, None),
        (16.2602, 2.0254, 1.7552),
        (-46.8538, 0.7319, None),
        (0.0, 1.8336, None),
        (19.6204, 1.4879, 1.80518),  # 10
        (9.9819, 4.0126, 1.63246),
        (-15.9375, d12, None),
        (-20.5049, 2.6406, 1.71736),
        (-15.2839, 1.7478, None),
        (-11.3428, 1.2559, 1.63246),  # 15
        (69.7644, d16, None),  # 16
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
