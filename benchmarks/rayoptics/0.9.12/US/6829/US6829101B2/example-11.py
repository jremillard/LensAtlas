"""Zoom lens, 7 elements, 4.50123 to 12.89931 mm, f/2.5978 to 4.5516. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.23  # no value depends on it

POSITIONS = {  # d4, d11, d13
    1: (12.83567, 2.53628, 0.92173),
    2: (3.766, 6.64793, 1.78312),
    3: (1.5, 13.12278, 0.99896),
}

ASPHERES = {  # surface: K, A4, A6, A8
    2: (0.0, -0.0010943, 3.8208e-05, -4.1725e-06),
    6: (0.0, -0.001547, 0.00010295, -3.2151e-06),
    9: (0.0, 0.00058224, -3.5184e-05, -1.2415e-06),
}  # fmt: skip


def rows(d4, d11, d13):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (75.8116, 0.7, 1.8061),  # 1
        (4.712, 2.0, None),
        (8.5819, 1.8, 1.84666),
        (21.0066, d4, None),
        (0.0, 1.2, None),  # 5
        (116.9933, 1.8, 1.61772),
        (-3.5, 0.7, 1.7725),
        (-6.0042, 0.15, None),
        (3.5277, 1.8, 1.618),
        (7.0, 0.7, 1.84666),  # 10
        (2.661, d11, None),
        (13.8625, 1.8, 1.48749),
        (-18.5488, d13, None),
        (0.0, 0.8, 1.51633),
        (0.0, 1.5, 1.54771),  # 15
        (0.0, 0.8, None),
        (0.0, 0.75, 1.51633),
        (0.0, 1.2102, None),  # 18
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
