"""Zoom lens, 5 elements, 38 to 105 mm, f/4.6 to 9.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d6, d8, d10
    1: (5.5, 16.407, 4.685, 7.472203),
    2: (5.447, 8.104, 4.861, 30.484788),
    3: (5.24, 2.998, 5.0, 69.025529),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -5.1554e-05, -2.387e-07, -2.1047e-09, 5.2734e-12),
    3: (0.0, -8.2534e-06, -1.7056e-07, 6.3689e-10, -1.1925e-11),
    7: (0.0, 5.7554e-06, 1.8904e-07, 2.8612e-09, -3.9082e-11),
    9: (0.0, 1.186e-06, -4.7085e-08, -3.0473e-09, 2.6984e-11),
}  # fmt: skip


def rows(d2, d6, d8, d10):
    """Surfaces 1 to 10: radius (0 is flat), thickness, index."""
    return [
        (30.79, 2.0, 1.72916),  # 1
        (21.539, d2, None),
        (83.346, 4.0, 1.80518),
        (31.29, 5.7, 1.56873),
        (-14.325, 1.0, None),  # 5
        (0.0, d6, None),
        (-25.798, 3.0, 1.58423),
        (-17.169, d8, None),
        (-12.318, 1.8, 1.72916),
        (-98.478, d10, None),  # 10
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
