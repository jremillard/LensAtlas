"""Projection lens, 14 elements, 9.7 mm, f/2.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.48  # no value depends on it

POSITIONS = {  # d6, d9, d27
    1: (19.39, 27.6, 0.005723226),
    2: (17.81, 29.18, 0.002892717),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16
    1: (-1.2, 0.00015318657, 1.9321882e-05, -6.029028e-07, 3.1844727e-09, 1.1173903e-10, -3.8537479e-13, -1.9362079e-14, -1.5270533e-16, -1.0859243e-19, 8.3988601e-20, 0.0, 0.0, 0.0, 0.0),
    2: (-4.7978309, 0.00019317991, 9.9369147e-06, -1.0652132e-07, -4.7427467e-09, -6.069529e-11, 4.3830166e-13, 3.8305432e-14, 6.0745261e-16, 8.1734549e-18, -4.6106932e-19, 0.0, 0.0, 0.0, 0.0),
    19: (-1.0, 0.0, 2.2305105e-05, -4.411517e-06, 1.3744741e-07, 4.2425789e-08, -3.0630131e-09, -3.0084105e-11, 6.0710895e-12, -1.27125e-15, -9.1140151e-17, 8.7683268e-19, 1.2258625e-17, 1.2270031e-18, -1.7414832e-19),
    20: (-1.0, 0.0, 3.1008126e-05, -4.6572069e-06, 2.934426e-07, 5.0516014e-09, 8.0491557e-10, -2.2535839e-10, 1.0065481e-11, -1.3089441e-14, -4.3958972e-16, 2.4644766e-17, 1.1163976e-18, 2.4224543e-18, -1.9988236e-19),
}  # fmt: skip


def rows(d6, d9, d27):
    """Surfaces 1 to 27: radius (0 is flat), thickness, index."""
    return [
        (-71.431, 7.0, 1.491),  # 1
        (-444.555, 9.77, None),
        (40.83, 2.2, 1.5168),
        (25.056, 7.56, None),
        (124.236, 1.8, 1.84666),  # 5
        (18.659, d6, None),
        (-24.262, 1.5, 1.64),
        (154.289, 5.0, 1.64769),
        (-31.952, d9, None),
        (47.14, 3.14, 1.84666),  # 10
        (-592.417, -1.0, None),
        (0.0, 12.54, None),
        (26.466, 1.2, 1.83481),
        (17.241, 9.18, 1.48749),
        (-29.88, 0.1, None),  # 15
        (-28.572, 1.91, 1.83481),
        (26.466, 7.58, 1.5168),
        (-31.749, 2.19, None),
        (2819.547, 3.2, 1.51007),
        (-199.982, 2.36, None),  # 20
        (-153.239, 1.5, 1.84666),
        (34.392, 6.5, 1.497),
        (-64.656, 0.4, None),
        (51.11, 8.39, 1.497),
        (-35.621, 12.2, None),  # 25
        (0.0, 26.3, 1.51633),
        (0.0, d27, None),  # 27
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
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
print(json.dumps(out))
