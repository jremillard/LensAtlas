"""Miniature camera lens, 6 elements, 3.245 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.16  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (0.51915, -0.070642, 0.048663, -0.12335, 0.023327, 0.054276, 0.014396, -0.037048),
    2: (3.0237, 0.010628, 0.039249, -0.26565, -0.063143, 0.30421, 0.2237, -0.43988),
    3: (1.3888, 0.072912, 0.014007, -0.21033, -0.086816, 0.17497, 0.22774, -0.4546),
    4: (0.0, -0.10466, 0.040057, -0.17123, 0.014575, 0.080024, -0.10898, 0.03202),
    5: (-4.1978, -0.11134, -0.054447, -0.094642, 0.00017228, 0.096795, 0.12413, -0.074532),
    6: (3.6542, -0.042462, -0.09758, -0.0082571, 0.059037, -0.0048256, -0.015793, 0.013241),
    7: (0.0, -0.12254, 0.036266, 0.026823, -0.024116, -0.0076451, 0.077772, -0.064796),
    8: (1.4458, -0.13131, 0.049491, 0.028107, 0.01108, 0.011826, 0.0056993, -0.000255),
    9: (-6.0415, -0.026048, -0.0042334, 0.0060909, 0.00055772, -0.0037642, -0.0019892, -0.00053571),
    10: (-5.2525, 0.040497, -0.017731, -0.0011113, 0.00035478, 0.00020451, 6.3284e-05, -2.8582e-05),
    11: (-7.2889, -0.073943, 0.011103, 0.00012916, -4.4571e-05, -5.2037e-06, -2.0574e-06, 3.2087e-07),
    12: (-4.5864, -0.039496, 0.0068057, -0.00095068, 5.3479e-05, -4.5437e-07, -7.4363e-08, 6.2952e-09),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.472, 0.22, 1.5445),  # 1
    (3.061, 0.035, None),
    (2.455, 0.446, 1.5445),
    (11.123, 0.17, None),
    (3.021, 0.23, 1.6613),  # 5
    (3.034, 0.316, None),
    (-4.335, 0.412, 1.5352),
    (-1.973, 0.189, None),
    (-0.762, 0.289, 1.6713),
    (-1.204, 0.039, None),  # 10
    (1.022, 0.875, 1.5352),
    (1.095, 0.968, None),
    (0.0, 0.21, 1.5168),
    (0.0, 0.1, None),  # 14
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
