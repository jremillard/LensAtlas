"""Zoom lens, 11 elements, 29.1 to 130.997 mm, f/4.15 to 7.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d7, d12, d16, d20
    1: (31.05, 25.55, 1.0, 7.4544, 38.375134),
    2: (15.7544, 8.9967, 2.8253, 5.4001, 69.584891),
    3: (11.7, 1.5286, 5.6678, 2.089, 106.932566),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, 1.7359e-06, -6.2967e-09, 2.5502e-12, -6.5694e-16, 0.0),
    3: (0.0, -8.2143e-07, 9.9854e-09, -1.4034e-11, 1.0488e-14, 0.0),
    18: (0.0, 3.1795e-05, 1.7015e-07, -1.0898e-09, 1.45e-11, -7.3896e-15),
}  # fmt: skip


def rows(d4, d7, d12, d16, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (117.0011, 6.3, 1.6398),  # 1
        (-183.8966, 0.1, None),
        (-263.786, 1.7, 1.7725),
        (25.8675, d4, None),
        (25.2364, 8.15, 1.6727),  # 5
        (-85.2309, 1.7, 1.788),
        (25.2434, d7, None),
        (28.0257, 1.5, 1.84666),
        (14.9126, 6.5, 1.72916),
        (562.1535, 0.15, None),  # 10
        (20.1736, 4.7, 1.497),
        (-118.8279, d12, None),
        (0.0, 1.1, None),
        (-79.0477, 3.5, 1.84666),
        (-13.6289, 1.44, 1.801),  # 15
        (29.0975, d16, None),
        (100.7239, 1.5, 1.7725),
        (130.5057, 0.15, None),
        (17.0659, 1.6, 1.48749),
        (20.0181, d20, None),  # 20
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
