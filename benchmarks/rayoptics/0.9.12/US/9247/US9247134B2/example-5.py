"""Camera lens, 9 elements, 23 mm, f/2.03. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d8, d11
    1: (1e10, 2.623, 5.073),
    2: (925.301, 3.506, 4.19),
    3: (234.0, 6.196, 1.5),
}

ASPHERES = {  # surface: K, A4, A6, A8
    12: (0.0, -2.44408e-05, -3.33996e-08, 0.0),
    13: (0.0, 4.37817e-05, -1.40417e-07, 3.65864e-10),
}  # fmt: skip


def rows(d8, d11):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (19.239, 1.5, 1.48749),  # 1
        (10.408, 9.874, None),
        (-12.658, 5.279, 1.83481),
        (-15.861, 0.2, None),
        (32.372, 0.8, 1.84666),  # 5
        (17.568, 4.615, 1.83481),
        (-61.4, 0.8, None),
        (0.0, d8, None),
        (-291.851, 0.8, 1.7433),
        (14.173, 3.043, 1.497),  # 10
        (95.544, d11, None),
        (23.372, 4.586, 1.58313),
        (-20.098, 0.2, None),
        (79.06, 0.8, 1.69895),
        (12.877, 2.229, 1.91082),  # 15
        (17.245, 19.578, None),
        (0.0, 3.0, 1.5168),
        (0.0, 0.99722, None),  # 18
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
out["bf_1"] = focus(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["image_2"] = focus(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, distance=distance)
out["image_3"] = focus(lens)
print(json.dumps(out))
