"""Projection lens with variable focal length, 8 elements, 1 mm, f/2.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.05  # no value depends on it

POSITIONS = {  # d4, d9, d19
    1: (0.761, 0.093, 0.001190748),
    2: (0.492, 0.296, 0.002019041),
    3: (0.747, 0.093, 0.001363792),
    4: (0.479, 0.296, 0.001578245),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    1: (0.0, 0.016904, 1.1528, 0.93333, -8.3828, 16.546, -17.465, 10.207, -2.5691),
    2: (0.0, 0.005704, 1.6987, -2.5955, 4.4328, -7.6542, 6.7226, -1.4115, -0.64643),
}  # fmt: skip


def rows(d4, d9, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (-4.709, 0.127, 1.491),  # 1
        (5.884, 0.283, None),
        (-163.042, 0.061, 1.5163),
        (1.07, d4, None),
        (2.203, 0.182, 1.8061),  # 5
        (-6.179, 0.494, None),
        (0.0, 1.0, None),
        (5.46, 0.131, 1.713),
        (-1.755, d9, None),
        (-1.156, 0.047, 1.8052),  # 10
        (2.214, 0.103, None),
        (-1.469, 0.257, 1.623),
        (-1.254, 0.056, None),
        (3.832, 0.286, 1.623),
        (-1.502, 0.111, None),  # 15
        (1.723, 0.211, 1.623),
        (5.68, 0.731, None),
        (0.0, 1.116, 1.5163),
        (0.0, d19, None),  # 19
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, *terms],  # starts with r^1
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
