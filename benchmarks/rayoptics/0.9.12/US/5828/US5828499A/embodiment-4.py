"""Zoom lens, 13 elements, 39.0006 to 154.0379 mm, f/3.91 to 10. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d9, d11, d19, d25
    1: (2.1462, 4.4295, 3.1455, 16.8906, 9.1076),
    2: (12.6178, 2.4454, 5.1296, 8.9876, 30.8846),
    3: (25.1286, 1.2625, 6.3125, 1.8874, 70.5056),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (0.0, -2.1071e-05, -4.0225e-08, -1.6187e-09, 9.7541e-12),
}  # fmt: skip


def rows(d3, d9, d11, d19, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (73.7629, 4.04, 1.48749),  # 1
        (-41.5931, 1.389, 1.86074),
        (-63.8442, d3, None),
        (-41.0431, 1.136, 1.79668),
        (22.0039, 0.884, None),  # 5
        (18.9015, 3.156, 1.78472),
        (-125.9017, 1.01, None),
        (-21.0658, 1.136, 1.79668),
        (-222.8375, d9, None),
        (440.1793, 2.146, 1.5168),  # 10
        (-20.2109, d11, None),
        (0.0, 2.273, None),
        (-44.7139, 1.263, 1.58518),
        (-63.0506, 0.379, None),
        (28.1801, 3.409, 1.48749),  # 15
        (-15.0147, 1.263, 1.86074),
        (-24.9142, 2.02, None),
        (-24.4953, 1.641, 1.49108),
        (-20.9632, d19, None),
        (-63.2488, 3.156, 1.80458),  # 20
        (-22.5391, 0.253, None),
        (-53.6956, 1.263, 1.79668),
        (-215.4205, 4.293, None),
        (-15.1489, 1.515, 1.77279),
        (-832.3912, d25, None),  # 25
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
