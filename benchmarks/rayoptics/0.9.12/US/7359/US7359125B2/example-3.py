"""Zoom lens, 16 elements, 15.292 to 26.748 mm, f/3.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 0.76  # no value depends on it

POSITIONS = {  # d11, d29
    1: (33.782, 37.003926),
    2: (17.223, 45.15065),
    3: (3.052, 57.345727),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (-0.6945, -8.6964e-06, -6.0609e-09, -4.5765e-12, -1.9302e-15),
    7: (-1.2488, 1.5526e-05, 9.7325e-09, -1.4757e-11, 3.0309e-14),
    29: (-0.7776, 5.3601e-06, 2.8112e-08, -1.411e-10, 2.941e-13),
}  # fmt: skip


def rows(d11, d29):
    """Surfaces 1 to 29: radius (0 is flat), thickness, index."""
    return [
        (63.7169, 3.5, 1.804),  # 1
        (33.5072, 10.3, None),
        (43.3838, 4.0, 1.6943),
        (17.2282, 10.6, None),
        (50.5012, 2.5, 1.741),  # 5
        (28.4514, 0.3, 1.55389),
        (33.2605, 11.95, None),
        (-65.8568, 1.0, 1.49782),
        (39.9794, 2.0, None),
        (43.1281, 6.3, 1.8044),  # 10
        (-233.3709, d11, None),
        (30.4383, 2.7, 1.5168),
        (61.5695, 6.792, None),
        (0.0, 1.5, None),
        (37.242, 1.0, 1.83481),  # 15
        (19.5075, 6.5782, 1.62374),
        (-119.8537, 6.5, None),
        (-30.8199, 1.8581, 1.83481),
        (130.1137, 0.1, None),
        (28.7604, 5.2883, 1.65844),  # 20
        (-109.0732, 0.9141, None),
        (69.3767, 1.333, 1.7725),
        (17.4517, 8.407, 1.49782),
        (-45.5775, 1.0, None),
        (155.7609, 7.5, 1.49782),  # 25
        (-17.9304, 1.0, 1.7859),
        (-328.5906, 1.6218, None),
        (9050.9522, 3.3019, 1.58913),
        (-47.9982, d29, None),  # 29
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
