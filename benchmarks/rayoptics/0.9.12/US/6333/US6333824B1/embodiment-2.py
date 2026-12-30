"""Zoom lens, 5 elements, 28.64 to 67.96 mm, f/4.65 to 11.03. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # d7, d11
    1: (9.85044, 6.6753),
    2: (4.9896, 21.1859),
    3: (1.8, 43.77995),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-0.0015, -0.00043261, -2.1976e-05, 9.1166e-08, 1.3275e-10),
    4: (0.0005, -0.00011509, -2.3823e-05, 3.9941e-07, -2.8692e-10),
    8: (-0.0543, 0.00012482, 1.2087e-06, 6.8679e-09, -5.8816e-13),
}  # fmt: skip


def rows(d7, d11):
    """Surfaces 1 to 11: radius (0 is flat), thickness, index."""
    return [
        (-101.5396, 1.0, 1.7847),  # 1
        (68.3296, 0.3, None),
        (12.8008, 1.5, 1.58423),
        (12.1942, 2.8953, None),
        (72.27, 2.8, 1.51633),  # 5
        (-8.9543, 0.8, None),
        (0.0, d7, None),
        (-33.148, 2.2093, 1.57501),
        (-24.5133, 4.7605, None),
        (-8.1596, 1.2, 1.72916),  # 10
        (-25.1338, d11, None),  # 11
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
