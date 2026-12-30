"""Zoom lens, 5 elements, 35 to 70 mm, f/5.4 to 8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d10
    1: (25.089, 35.016438),
    2: (12.004, 43.885898),
    3: (2.755, 56.424283),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.2759, -8.538e-06, -9.5837e-09, -1.7605e-10, 0.0),
    6: (-0.5991, 7.3404e-05, 6.0455e-07, 5.2059e-09, 6.5724e-11),
    9: (0.9469, -0.00057999, -4.1946e-06, 8.1235e-08, -3.5585e-09),
    10: (0.4468, -0.00033489, 1.6171e-06, 8.6077e-09, 0.0),
}  # fmt: skip


def rows(d4, d10):
    """Surfaces 1 to 10: radius (0 is flat), thickness, index."""
    return [
        (464.324, 1.82, 1.834),  # 1
        (19.353, 4.51, None),
        (25.836, 2.89, 1.78472),
        (64.436, d4, None),
        (0.0, 1.0, None),  # 5
        (10.29, 7.12, 1.56873),
        (-13.402, 1.5, 1.72342),
        (453.956, 5.26, None),
        (-19.639, 1.8, 1.72916),
        (-75.209, d10, None),  # 10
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
