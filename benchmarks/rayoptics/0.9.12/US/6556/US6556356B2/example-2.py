"""Zoom lens, 15 elements, 28.8 to 193.996 mm, f/3.61 to 5.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 17
EPD = 1.0  # no value depends on it

POSITIONS = {  # d7, d16, d23, d30
    1: (2.0274, 21.9978, 8.0239, 41.680539),
    2: (22.0944, 10.958, 4.5198, 67.059866),
    3: (40.3311, 2.047, 3.292, 80.057877),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (3.6571, 8.7915e-06, -1.0601e-08, 4.3226e-12, 9.7295e-14),
    24: (-1.49, -1.2005e-05, 2.5279e-08, 5.3759e-12, 2.5849e-13),
}  # fmt: skip


def rows(d7, d16, d23, d30):
    """Surfaces 1 to 30: radius (0 is flat), thickness, index."""
    return [
        (0.0, 3.0, 1.5168),  # 1
        (0.0, 3.87, None),
        (104.6936, 2.0, 1.84666),
        (56.1801, 8.0, 1.603),
        (638.1309, 0.15, None),  # 5
        (53.4848, 5.6, 1.713),
        (182.9089, d7, None),
        (165.346, 0.12, 1.5202),
        (92.4609, 1.0, 1.8042),
        (16.0243, 6.9, None),  # 10
        (-38.4504, 0.9, 1.7725),
        (69.2949, 0.2, None),
        (36.1887, 4.25, 1.84666),
        (-44.0866, 1.3, None),
        (-24.7174, 0.9, 1.755),  # 15
        (-333.4697, d16, None),
        (0.0, 1.0, None),
        (34.0807, 2.8, 1.6516),
        (-234.425, 0.1, None),
        (26.7167, 4.6, 1.497),  # 20
        (-35.8958, 0.4, None),
        (-30.752, 0.9, 1.834),
        (100.0, d23, None),
        (36.8654, 4.1, 1.56384),
        (-33.6307, 2.1, None),  # 25
        (40.3424, 1.5, 1.76182),
        (22.6704, 3.9, None),
        (-1268.6439, 5.45, 1.59551),
        (-11.9507, 1.1, 1.83481),
        (-54.4637, d30, None),  # 30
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
