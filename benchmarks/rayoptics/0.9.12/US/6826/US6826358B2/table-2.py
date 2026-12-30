"""Infrared channel of a reconnaissance camera, 1270 mm F/4, two mirrors and a relay. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 25
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-1.0, 0.0, 0.0, 0.0, 0.0),
    2: (-3.928273, 0.0, 0.0, 0.0, 0.0),
    12: (0.0, 2.06879036e-07, -3.7689133e-11, 3.31107253e-15, 0.0),
    17: (0.0, -3.91056018e-08, -8.45973765e-12, 2.72555565e-15, -6.67969631e-19),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-881.55662, -288.20872, "mirror"),  # 1
    (-454.91399, 471.08872, "mirror"),
    (368.3, 7.62, 1.40963),
    (0.0, 0.508, None),
    (0.0, 78.74, 1.40963),  # 5
    (0.0, 15.875, None),
    (0.0, 124.46, 3.42541),
    (0.0, 2.54, None),
    (133.00202, 15.24, 3.42541),
    (300.05782, 32.00908, None),  # 10
    (-178.5239, 8.89, 4.02437),
    (987.68197, 11.17346, None),
    (-90.85072, 8.89, 2.25183),
    (-255.02616, 1.62052, None),
    (-686.4223, 15.24, 3.42541),  # 15
    (-130.13436, 48.98644, None),
    (1258.0922, 10.16, 2.25183),
    (-257.77698, 23.42642, None),
    (57.08142, 8.89, 2.43314),
    (64.27978, 6.86308, None),  # 20
    (52.51958, 12.7, 2.25183),
    (36.33724, 15.6972, None),
    (0.0, 2.9972, 3.42541),
    (0.0, 5.8166, None),
    (0.0, 30.6578, None),  # 25
    (0.0, 1.016, 3.42541),
    (0.0, 54.102, None),  # 27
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
        glass = ["REFL"] if index == "mirror" else [index] if index else []
        sm.add_surface([radius, thickness, *glass])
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
# The patent leaves out the minus sign.
out["f"] = abs(focal_length(lens))
out["bf"] = focus(lens)
print(json.dumps(out))
