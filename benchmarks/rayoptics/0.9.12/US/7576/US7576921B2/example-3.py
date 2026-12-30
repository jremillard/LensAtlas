"""Zoom projection lens, 15 elements, 21.83 to 32.1 mm, f/1.85 to 2.63. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 18  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d9, d11, d13, d15, d18, d26, d32
    1: (2.8, 13.44, 24.48, 26.29, 2.22, 0.5, 5.02985),
    2: (2.8, 4.62, 22.52, 21.23, 11.9, 6.66, 5.063278),
    3: (2.8, 1.41, 9.73, 24.44, 14.77, 16.58, 5.108196),
    4: (3.16, 13.03, 24.48, 26.29, 2.22, 0.5, 5.040651),
    5: (2.46, 13.8, 24.48, 26.29, 2.22, 0.5, 5.0231),
    6: (3.16, 1.0, 9.73, 24.44, 14.77, 16.58, 5.131354),
    7: (2.46, 1.77, 9.73, 24.44, 14.77, 16.58, 5.093725),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.0, 2.283e-06, -1.004e-09, -1.424e-12, 3.264e-15, -3.502e-18),
    16: (0.0, -4.623e-06, 5.451e-09, -1.677e-10, 1.215e-12, -2.802e-15),
    17: (0.0, -2.353e-06, 8.993e-09, -1.912e-10, 1.45e-12, -3.511e-15),
}  # fmt: skip


def rows(d9, d11, d13, d15, d18, d26, d32):
    """Surfaces 1 to 32: radius (0 is flat), thickness, index."""
    return [
        (186.158, 4.09, 1.487),  # 1
        (-245.483, 0.4, None),
        (76.847, 0.05, 1.579),
        (69.745, 2.6, 1.806),
        (28.632, 8.71, None),  # 5
        (350.0, 3.6, 1.696),
        (29.071, 12.27, None),
        (-21.765, 2.0, 1.487),
        (-43.671, d9, None),
        (-32.725, 3.78, 1.806),  # 10
        (-28.57, d11, None),
        (137.206, 4.23, 1.834),
        (-109.678, d13, None),
        (40.509, 4.75, 1.487),
        (328.101, d15, None),  # 15
        (756.599, 2.71, 1.583),
        (-73.676, 0.5, None),
        (0.0, d18, None),
        (-53.227, 1.1, 1.834),
        (24.281, 7.94, 1.496),  # 20
        (-22.813, 1.46, None),
        (-20.629, 1.4, 1.834),
        (121.915, 5.92, 1.622),
        (-37.914, 0.5, None),
        (142.258, 8.96, 1.487),  # 25
        (-29.952, d26, None),
        (69.883, 3.3, 1.805),
        (358.487, 1.5, None),
        (0.0, 32.76, 1.516),
        (0.0, 5.0, None),  # 30
        (0.0, 21.0, 1.672),
        (0.0, d32, None),  # 32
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
