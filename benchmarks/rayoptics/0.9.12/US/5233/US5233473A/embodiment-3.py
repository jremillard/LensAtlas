"""Rigid endoscope, objective and five relay lenses, field 100 degrees. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 0.042  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    10: (0.0, 0.022391, -6.341e-09, 6.9384e-14),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.225, 1.51633),  # 1
    (0.0, 0.15, None),
    (0.0, 0.15, 1.788),
    (0.5376, 0.225, None),
    (0.0, 0.6378, 1.788),  # 5
    (0.0, 3.1128, 1.788),
    (-1.914, 0.075, None),
    (69.6402, 1.3277, 1.63854),
    (-1.2752, 0.5251, 1.84666),
    (-1.9409, 0.5034, None),  # 10
    (20.3978, 0.5251, 1.72825),
    (1.9913, 1.0427, 1.7725),
    (3.3243, 3.0005, None),
    (8.5327, 18.0031, 1.62004),
    (0.0, 1.2677, None),  # 15
    (11.594, 1.9878, 1.6516),
    (-2.6194, 1.0127, 1.8061),
    (-5.851, 2.1079, None),
    (0.0, 18.0031, 1.62004),
    (-8.5327, 3.0005, None),  # 20
    (8.5327, 18.0031, 1.62004),
    (0.0, 1.2677, None),
    (11.594, 1.9878, 1.6516),
    (-2.6194, 1.0127, 1.8061),
    (-5.851, 2.1079, None),  # 25
    (0.0, 18.0031, 1.62004),
    (-8.5327, 3.0005, None),
    (8.5327, 18.0031, 1.62004),
    (0.0, 1.2677, None),
    (11.594, 1.9878, 1.6516),  # 30
    (-2.6194, 1.0127, 1.8061),
    (-5.851, 2.1079, None),
    (0.0, 18.0031, 1.62004),
    (-8.5327, 3.0005, None),
    (8.5327, 18.0031, 1.62004),  # 35
    (0.0, 1.2677, None),
    (11.594, 1.9878, 1.6516),
    (-2.6194, 1.0127, 1.8061),
    (-5.851, 2.1079, None),
    (0.0, 18.0031, 1.62004),  # 40
    (-8.5327, 3.0005, None),
    (8.5327, 18.0031, 1.62004),
    (0.0, 1.2677, None),
    (11.594, 1.9878, 1.6516),
    (-2.6194, 1.0127, 1.8061),  # 45
    (-5.851, 2.1079, None),
    (0.0, 16.2628, 1.62004),
    (0.0, 1.6278, 1.51633),
    (-18.928, 1.578153, None),  # 49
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
lens = build(ROWS)
# The patent leaves out the minus sign.
out["f"] = abs(focal_length(lens))
out["image_height"] = None  # this program cannot calculate it
out["distortion"] = None  # this program cannot calculate it
print(json.dumps(out))
