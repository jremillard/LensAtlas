"""Video zoom lens, 11 elements, 3.53 to 66.91 mm, f/1.64. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.18  # no value depends on it

POSITIONS = {  # d5, d10, d15, d17, d23
    1: (0.53, 23.27, 7.13, 0.9, 5.249),
    2: (22.43, 1.37, 4.92, 3.12, 5.249),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    12: (-4.4416153, -0.0001038364, -2.256424e-07, 3.901273e-09, 1.918931e-13),
}  # fmt: skip


def rows(d5, d10, d15, d17, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (54.192, 0.95, 1.93603),  # 1
        (29.137, 5.32, 1.72258),
        (-590.325, 0.11, None),
        (28.051, 3.4, 1.81803),
        (71.739, d5, None),  # 5
        (93.501, 0.66, 1.82161),
        (7.791, 2.89, None),
        (-10.585, 0.64, 1.76494),
        (6.33, 2.88, 1.82037),
        (120.325, d10, None),  # 10
        (0.0, 1.38, None),
        (22.6778, 2.76, 1.61044),
        (-12.447, 0.41, None),
        (-12.089, 0.95, 1.86765),
        (-17.934, d15, None),  # 15
        (18.955, 2.38, 1.58865),
        (-30.836, d17, None),
        (16.815, 0.85, 1.81297),
        (6.828, 0.64, None),
        (12.861, 2.08, 1.47206),  # 20
        (-12.861, 1.0, None),
        (0.0, 3.7, 1.51633),
        (0.0, d23, None),  # 23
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
out["focal_length_wide"] = focal_length(lens)
print(json.dumps(out))
