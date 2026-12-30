"""Telephoto lens, 18 elements, 390.15 mm, f/2.91. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -1.72042e-08, -1.87003e-13, 2.28183e-18, -8.44369e-23),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (280.819, 13.31, 1.59349),  # 1
    (-662.008, 155.41, None),
    (83.002, 10.0, 1.43387),
    (2343.445, 0.2, None),
    (246.274, 1.7, 1.85478),  # 5
    (51.565, 1.83, None),
    (52.263, 11.35, 1.43387),
    (705.477, 9.27, None),
    (52.406, 5.29, 1.89286),
    (105.791, 0.3, None),  # 10
    (76.403, 1.5, 1.65412),
    (31.854, 13.02, 1.43875),
    (-2658.46, 2.0, None),
    (668.114, 1.2, 1.83481),
    (41.557, 18.61, None),  # 15
    (0.0, 2.1, None),
    (-336.337, 2.76, 1.43875),
    (-67.619, 1.0, None),
    (228.172, 3.68, 1.80518),
    (-75.22, 1.3, 1.6968),  # 20
    (53.781, 3.35, None),
    (-81.585, 1.2, 1.618),
    (118.4, 3.46, None),
    (87.428, 2.72, 1.84666),
    (-507.253, 3.5, None),  # 25
    (0.0, 2.0, 1.51633),
    (0.0, 15.47, None),
    (-362.217, 6.49, 1.66565),
    (-36.199, 1.7, 1.43875),
    (63.962, 6.24, None),  # 30
    (92.212, 10.06, 1.66565),
    (-39.445, 1.2, 1.94595),
    (-263.53, 0.2, None),
    (53.267, 2.86, 1.72047),
    (79.604, 54.9, None),  # 35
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
lens = build(ROWS)
out["f"] = focal_length(lens)
out["bf"] = focus(lens)
print(json.dumps(out))
