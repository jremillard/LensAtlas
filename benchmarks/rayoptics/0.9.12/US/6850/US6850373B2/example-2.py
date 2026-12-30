"""Zoom lens, 9 elements, 6.04972 to 17.99216 mm, f/2.8 to 3.9842. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.3  # no value depends on it

POSITIONS = {  # d8, d11, d12, d14, d19, d23
    1: (11.57476, 0.95647, 1.4345, 4.15447, 6.27292, 0.9602),
    2: (7.09532, 5.43485, 6.00801, 2.21894, 3.63457, 0.9602),
    3: (0.95447, 11.57823, 9.90933, 0.97868, 0.97395, 0.9602),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, -0.00014385, -1.5962e-06, 3.4139e-08, -8.3837e-10),
    9: (0.0, -5.6504e-05, 7.1962e-08, 5.951e-09, 0.0),
    16: (0.0, 0.00022972, 3.0217e-06, -1.0499e-07, 5.783e-09),
}  # fmt: skip


def rows(d8, d11, d12, d14, d19, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (45.3203, 1.1, 1.7432),  # 1
        (11.8037, 2.5, None),
        (0.0, 12.5, 1.8061),
        (0.0, 0.4, None),
        (16.2211, 1.2, 1.7433),  # 5
        (9.0671, 0.4611, None),
        (14.4963, 1.82, 1.84666),
        (26.0382, d8, None),
        (14.0677, 3.5782, 1.6935),
        (-10.0812, 0.7, 1.84666),  # 10
        (-23.3575, d11, None),
        (0.0, d12, None),
        (-8.5467, 0.7, 1.497),
        (15.2744, d14, None),
        (-14210.0, 2.8906, 1.58913),  # 15
        (-7.2797, 0.1, None),
        (7.8321, 3.7517, 1.48749),
        (-27.9866, 0.7, 1.84666),
        (19.9907, d19, None),
        (0.0, 1.44, 1.54771),  # 20
        (0.0, 0.8, None),
        (0.0, 0.8, 1.51633),
        (0.0, d23, None),  # 23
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


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
