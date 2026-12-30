"""Zoom lens, 9 elements, 18.60 to 53.00 mm, f/3.4 to 5.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.93  # no value depends on it

POSITIONS = {  # d10, d19
    1: (40.43, 37.405899),
    2: (5.8, 74.21013),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    10: (0.0, -2.9175e-05, -3.6407e-08, -7.0866e-10, 5.5257e-12, -1.9195e-14),
}  # fmt: skip


def rows(d10, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (417.869, 3.06, 1.64769),  # 1
        (-417.869, 0.3, None),
        (52.769, 1.2, 1.713),
        (16.014, 6.1, None),
        (40.377, 1.0, 1.78964),  # 5
        (17.579, 3.48, None),
        (33.22, 3.68, 1.80094),
        (129.96, 0.2, None),
        (58.685, 1.9, 1.52538),
        (58.914, d10, None),  # 10
        (0.0, 0.6, None),
        (33.947, 2.31, 1.60311),
        (-150.945, 0.28, None),
        (20.221, 4.58, 1.53005),
        (3654.436, 1.53, None),  # 15
        (-54.618, 6.0, 1.6727),
        (16.779, 1.13, None),
        (44.964, 5.3, 1.51742),
        (-25.303, d19, None),  # 19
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
print(json.dumps(out))
