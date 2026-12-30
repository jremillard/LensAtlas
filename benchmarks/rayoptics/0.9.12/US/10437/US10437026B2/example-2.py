"""Zoom lens, 12 elements, 18.5 to 53.6 mm, f/3.6 to 5.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 0.92  # no value depends on it

POSITIONS = {  # d7, d12, d16, d21
    1: (29.39, 1.59, 14.78, 38.853887),
    2: (8.52, 7.6, 8.77, 52.645382),
    3: (1.7, 12.18, 4.19, 68.684452),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-1.0, 2.242e-05, 1.02e-08, 1.0764e-10, 6.2354e-14),
}  # fmt: skip


def rows(d7, d12, d16, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (116.595, 1.9, 1.5168),  # 1
        (16.6, 0.15, 1.5539),
        (13.845, 10.7, None),
        (-87.169, 1.4, 1.5168),
        (65.0, 0.1, None),  # 5
        (34.878, 2.8, 1.8467),
        (60.763, d7, None),
        (48.8, 1.0, 1.6889),
        (16.779, 4.0, 1.5168),
        (-69.242, 0.1, None),  # 10
        (21.789, 2.5, 1.4875),
        (-183.971, d12, None),
        (0.0, 3.8, None),
        (-46.101, 2.1, 1.8052),
        (-13.882, 1.0, 1.7725),  # 15
        (58.127, d16, None),
        (-113.509, 2.2, 1.7725),
        (-25.375, 0.1, None),
        (62.209, 4.3, 1.5182),
        (-17.5, 1.0, 1.8052),  # 20
        (-80.164, d21, None),  # 21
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
