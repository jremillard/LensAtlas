"""Zoom lens, 7 elements, 52.5 to 9.25 mm, f/2.21 to 1.63. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.46  # no value depends on it

POSITIONS = {  # d4, d8, d9, d14, d16
    1: (29.598, 1.4, 5.2, 5.0, 13.777045),
    2: (14.206, 16.791, 2.479, 7.721, 13.777859),
    3: (2.0, 28.998, 5.105, 5.095, 13.777785),
}

ASPHERES = {  # surface: K, A4, A6, A8
    8: (0.0, -0.00010906, -1.4505e-07, -1.8237e-08),
    11: (0.0, 3.976e-05, 4.499e-08, 6.7384e-10),
    14: (0.0, 4.7188e-06, 1.3754e-08, -2.244e-10),
}  # fmt: skip


def rows(d4, d8, d9, d14, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (29.872, 1.5, 1.84666),  # 1
        (20.258, 1.4, None),
        (21.604, 5.1, 1.713),
        (540.678, d4, None),
        (-91.246, 1.2, 1.7725),  # 5
        (8.453, 3.7, None),
        (65.493, 1.9, 1.84666),
        (-107.862, d8, None),
        (0.0, d9, None),
        (72.053, 3.0, 1.713),  # 10
        (-37.462, 7.5, None),
        (109.869, 1.3, 1.84666),
        (19.982, 5.4, 1.618),
        (-17.991, d14, None),
        (0.0, 5.0, 1.5168),  # 15
        (0.0, d16, None),  # 16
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
