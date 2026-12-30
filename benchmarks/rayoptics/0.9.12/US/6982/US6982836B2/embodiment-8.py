"""Zoom lens, 12 elements, 5.94 to 56.6 mm, f/2.8 to 3.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.3  # no value depends on it

POSITIONS = {  # d5, d12, d15, d20, d22
    1: (1.04, 22.65, 13.07, 0.8, 5.49),
    2: (12.97, 10.72, 9.35, 4.52, 5.49),
    3: (21.24, 2.45, 12.65, 1.22, 5.49),
}

ASPHERES = {  # surface: K, A4, A6
    13: (-1.0, 1.1048e-05, 0.0),
    16: (-1.0, -6.3958e-05, -1.0148e-07),
}  # fmt: skip


def rows(d5, d12, d15, d20, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (56.804, 1.4, 1.84666),  # 1
        (28.04, 5.83, 1.48749),
        (-125.705, 0.1, None),
        (25.307, 4.04, 1.7725),
        (90.627, d5, None),  # 5
        (72.399, 0.9, 1.883),
        (7.728, 2.61, None),
        (-16.628, 3.45, 1.84666),
        (-6.057, 0.9, 1.883),
        (49.892, 0.29, None),  # 10
        (22.629, 1.85, 1.65446),
        (-74.164, d12, None),
        (12.902, 2.46, 1.43426),
        (-13.82, 0.9, 1.62588),
        (-43.931, d15, None),  # 15
        (15.88, 3.0, 1.58913),
        (-36.236, 5.23, None),
        (16.498, 1.0, 1.84666),
        (6.824, 3.0, 1.51742),
        (22.141, d20, None),  # 20
        (0.0, 1.7, 1.51633),
        (0.0, d22, None),  # 22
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
