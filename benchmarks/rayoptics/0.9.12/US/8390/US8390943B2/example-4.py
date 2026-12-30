"""Camera lens, 7 elements, 17.4 mm, f/2.89. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 0.82  # no value depends on it

POSITIONS = {  # object distance, d11, d13
    1: (1e10, 1.8, 14.86),
    2: (155.67, 6.87, 9.79),
}

ASPHERES = {  # surface: K, A4, A6, A8
    10: (-8.323, 1.43803e-05, 2.70208e-08, -1.15996e-09),
    11: (9.024, 3.74844e-05, -5.71708e-10, -4.43968e-11),
    12: (-2.677, 1.02373e-05, -6.51161e-08, 4.34427e-10),
    13: (-1.407, 7.77734e-07, 7.60175e-08, 0.0),
}  # fmt: skip


def rows(d11, d13):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (17.84, 0.56, 1.48749),  # 1
        (7.43, 1.88, None),
        (18.522, 2.1, 1.834),
        (-22.398, 0.86, 1.56732),
        (22.062, 1.84, None),  # 5
        (0.0, 3.9, None),
        (-12.226, 1.64, 1.75265),
        (20.027, 5.42, 1.72669),
        (-11.18, 0.15, None),
        (37.205, 2.23, 1.7432),  # 10
        (-38.408, d11, None),
        (-82.0, 1.0, 1.53071),
        (168.0, d13, None),
        (0.0, 4.05, 1.51633),
        (0.0, 2.04, None),  # 15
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
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["image_2"] = focus(lens)
print(json.dumps(out))
