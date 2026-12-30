"""Zoom lens, 7 elements, 29 to 77.5 mm, f/4.18 to 11.17. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d9, d15
    1: (10.4871, 8.1549),
    2: (2.1896, 53.088),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    12: (-0.17577719, 3.168662529001e-05, -2.276086369473e-07, 7.881860683163e-10, 8.019071244886e-12),
}  # fmt: skip


def rows(d9, d15):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (11.82961, 1.45, 1.682),  # 1
        (19.19428, 1.1129, None),
        (-16.30584, 2.7502, 1.835),
        (8.74664, 0.0278, None),
        (8.74664, 3.2112, 1.497),  # 5
        (-14.05729, 2.0, None),
        (24.79135, 3.4, 1.555),
        (-13.77877, 0.7, None),
        (0.0, d9, None),
        (-48.27016, 2.75, 1.73361),  # 10
        (-14.31991, 1.9421, None),
        (-11.29668, 0.8, 1.835),
        (-24.27405, 1.412, None),
        (-13.75348, 0.8, 1.835),
        (-150.32928, d15, None),  # 15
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
