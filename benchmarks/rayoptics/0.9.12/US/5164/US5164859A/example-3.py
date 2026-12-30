"""Zoom lens, 9 elements, 28.9 to 68 mm, f/3.5 to 8.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d11, d17
    1: (12.84, 8.55),
    2: (3.44, 52.3),
}

ASPHERES = {  # surface: K, A4, A6, A8
    2: (0.0, 4.2225508e-05, 1.7295002e-08, 8.5028257e-09),
    11: (0.0, 5.5112514e-05, 1.736811e-07, -2.0407004e-09),
}  # fmt: skip


def rows(d11, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (175.046, 1.2, 1.73077),  # 1
        (25.922, 4.04, None),
        (-17.007, 1.1, 1.83481),
        (-92.259, 0.5, None),
        (27.14, 5.68, 1.68893),  # 5
        (-67.744, 0.77, None),
        (17.744, 4.42, 1.49782),
        (-11.279, 1.2, 1.84666),
        (-17.769, 0.1, None),
        (-125.499, 1.5, 1.73077),  # 10
        (-43.767, d11, None),
        (-31.042, 2.82, 1.80518),
        (-16.145, 2.89, None),
        (-13.421, 1.35, 1.834),
        (-24.923, 1.5, None),  # 15
        (-14.966, 1.4, 1.834),
        (-68.017, d17, None),  # 17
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
