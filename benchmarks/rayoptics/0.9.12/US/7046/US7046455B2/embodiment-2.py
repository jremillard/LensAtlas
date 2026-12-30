"""Zoom lens, 4 elements, 39 to 77.5 mm, f/6.1 to 12.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # d7, d9
    1: (18.124, 12.316),
    2: (13.109, 28.492),
    3: (9.555, 51.259),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (-0.4038, -2.5204e-05, -4.1381e-06, 3.7364e-07, -9.9985e-09, 2.7255e-11),
    4: (1.5353, 3.7754e-05, -4.5236e-06, 5.0344e-07, -1.3867e-08, 0.0),
}  # fmt: skip


def rows(d7, d9):
    """Surfaces 1 to 9: radius (0 is flat), thickness, index."""
    return [
        (-18.57, 1.6, 1.64769),  # 1
        (-52.7, 0.5, None),
        (19.22, 2.1, 1.49241),
        (23.007, 2.77, None),
        (26.31, 5.69, 1.51633),  # 5
        (-15.8, 0.8, None),
        (0.0, d7, None),
        (-12.31, 1.5, 1.51633),
        (-146.55, d9, None),  # 9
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
