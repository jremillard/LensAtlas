"""Infrared lens, 4 elements, 1.703 mm, f/1.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 0.085  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (0.33932, 0.042183, -1.3901, 11.976, -53.184, 110.57, -84.274),
    4: (-8.5789, 0.36443, -5.7797, 38.67, -133.9, 226.36, -142.9),
    5: (2.9736, 0.12379, -9.6165, 57.323, -176.68, 288.68, -183.32),
    6: (-0.72507, -2.2628, 14.039, -39.322, 59.023, -44.795, 14.332),
    7: (-0.37982, -2.4769, 21.453, -64.453, 101.67, -81.991, 27.275),
    8: (-1.8921, 0.70739, -2.8563, 7.0128, -11.66, 10.747, -3.81),
    9: (-7.8723, 0.069304, -1.7039, 2.8451, -2.1233, 0.78763, -0.11709),
    10: (-3.4386, -0.27835, -0.032848, 0.1661, -0.080593, -0.0021614, 0.0061709),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.057, None),  # 1
    (0.0, -0.057, None),
    (1.266, 0.427, 1.5275),
    (15.632, 0.327, None),
    (-1.629, 0.566, 1.6157),  # 5
    (-0.668, 0.034, None),
    (-0.718, 0.301, 1.5275),
    (-0.807, 0.031, None),
    (0.957, 0.309, 1.5275),
    (0.508, 0.716, None),  # 10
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
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
