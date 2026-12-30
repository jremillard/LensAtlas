"""Miniature camera lens, 4 elements, 4.532 mm, f/2.83. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.23  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    1: (-0.8385, -0.002915, 0.03578, -0.02369, -0.02004, 0.1084, -0.105, 0.007265, 0.02939),
    2: (-98.0, 0.0204, -0.03325, 0.06091, -0.03524, -0.009887, -0.09646, 0.1025, 0.01835),
    3: (-22.62, -0.005563, 0.05508, -0.07271, 0.07239, -0.1152, -0.03895, 0.1935, -0.07363),
    4: (-2.036, 0.02608, -0.05864, 0.2063, -0.1591, -0.05602, 0.0658, 0.0922, -0.05941),
    5: (8.851, -0.003426, -0.04252, 0.03177, 0.05417, -0.0812, -0.008275, 0.05353, -0.02186),
    6: (-48.25, -0.2051, 0.01747, 0.08064, -0.02655, -0.01453, 0.005168, 0.00769, -0.003104),
    7: (-90.0, -0.1823, -0.02695, -0.008447, 0.01818, 0.01097, -0.002722, -0.001256, 0.0001482),
    8: (-8.71, -0.1022, 0.03326, -0.02904, 0.02459, -0.01466, 0.00214, 0.001417, -0.0004323),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.753, 0.7, 1.531),  # 1
    (99.176, 0.085, None),
    (9.927, 0.44, 1.614),
    (2.943, 0.997, None),
    (-20.466, 0.767, 1.531),  # 5
    (-2.421, 0.6, None),
    (-4664.872, 0.491, 1.51),
    (1.642, 0.5, None),
    (0.0, 0.145, 1.516),
    (0.0, 0.287, None),  # 10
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
