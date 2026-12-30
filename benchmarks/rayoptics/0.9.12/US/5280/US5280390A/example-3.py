"""Zoom lens, 9 elements, 25.9 to 48.7 mm, f/3.9 to 7.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d11, d17
    1: (8.349, 8.5),
    2: (1.552, 36.37),
}

ASPHERES = {  # surface: K, A4, A6, A8
    2: (0.0, 5.4118651e-06, 3.1939602e-07, -3.4980168e-09),
    11: (0.0, 0.00011905908, 2.3921033e-07, 4.6485914e-09),
}  # fmt: skip


def rows(d11, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (-525.996, 1.5, 1.73077),  # 1
        (10.96, 4.005, None),
        (-60.102, 1.5, 1.834),
        (-71.037, 0.15, None),
        (15.703, 3.41, 1.72047),  # 5
        (-484.431, 5.299, None),
        (20.33, 3.619, 1.48749),
        (-10.67, 1.4, 1.84666),
        (-17.722, 2.272, None),
        (-17.208, 1.35, 1.49176),  # 10
        (-13.36, d11, None),
        (-18.544, 2.286, 1.80518),
        (-13.991, 2.434, None),
        (-18.837, 1.35, 1.8061),
        (-28.759, 3.161, None),  # 15
        (-11.0, 1.4, 1.834),
        (-32.119, d17, None),  # 17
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
