"""Zoom lens, 10 elements, 28.9 to 78.03 mm, f/3.5 to 8.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d12, d18
    1: (3.47, 10.43, 8.46),
    2: (6.85, 4.99, 26.81),
    3: (9.62, 2.15, 50.19),
}

ASPHERES = {  # surface: K, A4, A6, A8
    12: (0.0, 6.5631e-05, -4.88378e-08, 7.39501e-10),
}  # fmt: skip


def rows(d4, d12, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (-71.73, 1.5, 1.80518),  # 1
        (140.769, 0.15, None),
        (61.864, 4.2, 1.7725),
        (-47.498, d4, None),
        (-17.836, 1.3, 1.83481),  # 5
        (12.322, 4.3, 1.80518),
        (-176.071, 2.48, None),
        (18.502, 6.42, 1.48749),
        (-11.136, 1.9, 1.80518),
        (-28.879, 0.1, None),  # 10
        (65.143, 2.6, 1.58913),
        (-17.705, d12, None),
        (-280.995, 3.2, 1.80518),
        (-21.084, 0.1, None),
        (-40.78, 1.3, 1.83481),  # 15
        (98.461, 3.83, None),
        (-12.63, 1.4, 1.804),
        (-346.647, d18, None),  # 18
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
