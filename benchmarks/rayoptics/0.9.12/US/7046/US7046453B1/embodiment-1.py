"""Zoom lens, 5 elements, 5.486 to 9.223 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.27  # no value depends on it

POSITIONS = {  # d2, d7, d11
    1: (5.133, 0.431, 0.5),
    2: (2.201, 3.363, 0.5),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (10.0, -0.00650884, 0.00095877, -6.57142e-05, -9.37298e-08, 1.84416e-07),
    2: (-15.604, 0.0189365, -0.00659529, 0.00185936, -0.000276315, 1.6612e-05),
    6: (10.0, -0.0410924, -0.000870482, 0.0106907, -0.0101026, 0.00290921),
    7: (-10.0, -0.00267435, -0.000428714, 0.00397223, -0.00191713, 0.000313116),
}  # fmt: skip


def rows(d2, d7, d11):
    """Surfaces 1 to 11: radius (0 is flat), thickness, index."""
    return [
        (15.17, 0.6, 1.53),  # 1
        (4.184, d2, None),
        (2.7, 2.6, 1.714),
        (-4.896, 0.4, 1.806),
        (-16.37, 0.4, None),  # 5
        (-5.145, 0.6, 1.586),
        (4.029, d7, None),
        (39.38, 1.672, 1.517),
        (-5.329, 2.23, None),
        (0.0, 0.3, 1.517),  # 10
        (0.0, d11, None),  # 11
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["bf_2"] = focus(lens)
print(json.dumps(out))
