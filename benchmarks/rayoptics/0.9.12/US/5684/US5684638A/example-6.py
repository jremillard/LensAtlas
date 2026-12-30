"""Zoom lens, 6 elements, 38 to 105 mm, f/4.6 to 9.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d12
    1: (13.924, 8.807041),
    2: (7.13, 30.135204),
    3: (2.999, 65.969812),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -0.00020684, -4.3984e-07, 6.7556e-09, 1.3382e-11),
    2: (0.0, -0.00014901, 2.6974e-08, 9.4091e-09, -1.5874e-11),
    7: (0.0, -8.5809e-06, 7.3875e-08, -6.2773e-10, 0.0),
    9: (0.0, 3.5461e-05, 3.4989e-07, 4.6153e-10, 0.0),
    11: (0.1237, 2.7011e-05, 2.3684e-08, 1.5315e-09, 0.0),
}  # fmt: skip


def rows(d8, d12):
    """Surfaces 1 to 12: radius (0 is flat), thickness, index."""
    return [
        (169.47, 2.0, 1.72916),  # 1
        (65.946, 2.5, None),
        (-367.488, 4.0, 1.801),
        (22.822, 3.2, 1.56873),
        (-24.472, 0.2, None),  # 5
        (-165.85, 3.0, 1.56883),
        (-17.64, 1.0, None),
        (0.0, d8, None),
        (-85.861, 3.0, 1.58423),
        (-31.341, 5.0, None),  # 10
        (-11.604, 1.8, 1.72916),
        (-137.123, d12, None),  # 12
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
