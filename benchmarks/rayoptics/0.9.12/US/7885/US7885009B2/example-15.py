"""Projection lens, 6 elements, 8 mm, f/3.01. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.4  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16, A17, A18, A19, A20
    1: (6.2297, -0.0015722, 0.0029996, -0.00045749, -8.6309e-05, 2.0006e-06, 2.7884e-06, 3.563e-07, 3.812e-09, -4.8195e-08, 4.9639e-09, 9.0705e-10, -1.8973e-10, 0.0, 0.0, 4.4873e-27, 4.4616e-29, 1.6121e-29, 1.6121e-31),
    2: (-0.5965, -5.827e-05, 0.0017781, 0.0015505, -0.00063307, -1.2882e-06, 2.1714e-05, -2.2774e-06, 1.1914e-06, -7.8052e-07, 2.7517e-07, -3.9745e-08, 0.0, 0.0, 4.4873e-25, 1.6474e-25, 1.6121e-27, 1.6121e-29, 1.6121e-31),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (14.269, 0.892, 1.8035),  # 1
    (4.239, 2.599, None),
    (-162.787, 2.473, 1.8467),
    (-12.513, 2.233, None),
    (0.0, 2.469, None),  # 5
    (-10.863, 2.293, 1.8),
    (-7.392, 0.0, None),
    (0.0, 3.927, None),
    (-112.978, 0.761, 1.8467),
    (9.47, 3.187, 1.497),  # 10
    (-11.383, 5.609, None),
    (18.755, 3.726, 1.713),
    (-37.347, 1.293, None),
    (0.0, 13.6, 1.5163),
    (0.0, 0.01419345, None),  # 15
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
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
