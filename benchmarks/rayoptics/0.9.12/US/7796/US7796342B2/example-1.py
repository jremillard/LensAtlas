"""Capsule endoscope objective, 4 elements, 1 mm, f/1.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.05  # no value depends on it
DISTANCE = 19.4022  # of the object

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16, A17, A18, A19, A20
    3: (-1.0, 0.0064662, -0.0010823, 0.0012994, 0.001277, -0.00083443, -0.00023103, 0.00015397, 1.5083e-06, 1.3272e-08, 3.5637e-10, 1.9565e-11, 9.4627e-13, 5.195e-14, 2.8521e-15, 1.5658e-16, 8.5961e-18, 4.7193e-19, 2.5909e-20),
    4: (-1.0, 0.043222, 0.012853, 0.0053203, -0.0053685, -0.0035806, 0.0026181, 7.1885e-06, 2.8852e-07, 5.6322e-09, 3.1396e-10, 1.7236e-11, 9.4627e-13, 5.195e-14, 2.8521e-15, 1.5658e-16, 8.5961e-18, 4.7193e-19, 2.5909e-20),
    5: (-1.0, -0.0050859, -0.034693, -0.01368, -0.031221, -0.0047545, -0.0033105, -6.5527e-06, -4.0152e-08, 5.7187e-09, 3.1396e-10, 1.7236e-11, 9.4627e-13, 5.195e-14, 2.8521e-15, 1.5658e-16, 8.5961e-18, 4.7193e-19, 2.5909e-20),
    6: (-1.0, 0.0058988, -0.017335, 0.011859, -0.018205, 0.0042313, -0.00028733, 1.9037e-06, 1.0417e-07, 5.7187e-09, 3.1396e-10, 1.7236e-11, 9.4627e-13, 5.195e-14, 2.8521e-15, 1.5658e-16, 8.5961e-18, 4.7193e-19, 2.5909e-20),
    8: (-1.0, 0.02128, 0.0049107, 0.028814, -0.017732, 1.3438e-05, -0.001428, 0.00034946, 4.5382e-07, 5.7187e-09, 3.1396e-10, 1.7236e-11, 9.4627e-13, 5.195e-14, 2.8521e-15, 1.5658e-16, 8.5961e-18, 4.7195e-19, 2.5909e-20),
    9: (-1.0, -0.023316, 0.0026397, 0.0025619, 0.00045554, -0.00033893, -0.00088711, -0.00056674, 1.5669e-07, 5.7187e-09, 3.1396e-10, 1.7236e-11, 9.4627e-13, 5.195e-14, 2.8521e-15, 1.5658e-16, 8.5961e-18, 4.7193e-19, 2.5909e-20),
    10: (-1.0, -0.027029, 0.0058249, 0.00026211, -0.0038849, 0.0019742, 7.5091e-05, -0.00061615, 7.6879e-05, 3.0862e-07, 3.168e-10, 1.7236e-11, 9.4627e-13, 5.195e-14, 2.8521e-15, 1.5658e-16, 8.5961e-18, 4.7193e-19, 2.5909e-20),
    11: (-1.0, 0.012528, -0.0049044, 0.0026159, -0.000553, -0.00076048, 7.9145e-05, 0.00041644, 0.0001119, 4.3744e-08, 3.1388e-10, 1.7236e-11, 9.4627e-13, 5.195e-14, 2.8521e-15, 1.5658e-16, 8.5961e-18, 4.7193e-19, 2.5909e-20),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (10.1884, 1.4572, 1.575),  # 1
    (7.8196, 6.2476, None),
    (-117.6982, 0.3795, 1.53039),
    (1.5604, 0.9144, None),
    (-3.3005, 1.1967, 1.53039),  # 5
    (-1.361, 0.0054, None),
    (0.0, 1.123, None),
    (-4.3483, 1.289, 1.53039),
    (-1.8179, 0.1822, None),
    (1.894, 1.5094, 1.53039),  # 10
    (-4.3858, 0.1761, None),
    (0.0, 0.9927, 1.5592),
    (0.0, 0.0, None),  # 13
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["bf"] = focus(lens)
print(json.dumps(out))
