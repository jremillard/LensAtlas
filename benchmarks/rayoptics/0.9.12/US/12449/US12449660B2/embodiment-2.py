"""Headset eyepiece, 3 elements, 25.91 to 24.66 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d17
    1: (5.09, 1.083),
    2: (0.3, 5.873),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    2: (-8.4795, -0.00010458, 1.9169e-06, -2.877e-08, 2.7359e-10, -1.5173e-12, 4.4962e-15, -5.4338e-18),
    3: (4.8915, -0.00010951, 1.3655e-06, -1.7617e-08, 1.5101e-10, -7.6414e-13, 2.0601e-15, -2.2155e-18),
    8: (1.3411, -8.0111e-05, 1.0501e-06, -7.051e-09, 2.6831e-11, -5.9221e-14, 7.2046e-17, -3.7869e-20),
    9: (3.4004, -9.5783e-07, 5.498e-08, -3.962e-10, 1.4457e-12, -2.9684e-15, 3.282e-18, -1.5342e-21),
    10: (1.3411, -8.0111e-05, 1.0501e-06, -7.051e-09, 2.6831e-11, -5.9221e-14, 7.2046e-17, -3.7869e-20),
    16: (1.3411, -8.0111e-05, 1.0501e-06, -7.051e-09, 2.6831e-11, -5.9221e-14, 7.2046e-17, -3.7869e-20),
    17: (3.4004, -9.5783e-07, 5.498e-08, -3.962e-10, 1.4457e-12, -2.9684e-15, 3.282e-18, -1.5342e-21),
}  # fmt: skip


def rows(d3, d17):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (0.0, 12.0, None),  # 1
        (114.783, 5.251, 1.544),
        (-70.92, d3, None),
        (0.0, 0.1, 1.533),
        (0.0, 0.1, 1.533),  # 5
        (0.0, 0.1, 1.533),
        (0.0, 8.559, 1.544),
        (-70.046, 3.787, 1.661),
        (-98.349, -3.787, "mirror"),
        (-70.046, -8.559, 1.544),  # 10
        (0.0, -0.1, 1.533),
        (0.0, -0.1, 1.533),
        (0.0, 0.1, "mirror"),
        (0.0, 0.1, 1.533),
        (0.0, 8.559, 1.544),  # 15
        (-70.046, 3.787, 1.661),
        (-98.349, d17, None),
        (0.0, 0.1, 1.533),  # 18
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
        glass = ["REFL"] if index == "mirror" else [index] if index else []
        sm.add_surface([radius, thickness, *glass])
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
print(json.dumps(out))
