"""Wide-angle lens, 6 elements, 2.858 mm, f/2.399. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.14  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    3: (-2.38908, 0.013077, -0.010987, 0.0055695, -0.0014012, 0.00013441, 3.3215e-05, -1.4743e-05, 2.2259e-06, -1.2382e-07),
    4: (-84.8371, 0.043644, -0.084877, 0.091201, -0.064039, 0.031157, -0.010233, 0.0021601, -0.00026512, 1.4393e-05),
    5: (-2.55287, 0.052637, -0.082553, 0.093093, -0.071602, 0.038141, -0.013627, 0.0031063, -0.00040818, 2.3535e-05),
    6: (-18.4881, 0.012414, -0.0036594, 0.0040775, -0.0048129, 0.0044718, -0.0026127, 0.00092692, -0.00018366, 1.5654e-05),
    7: (-5.12851, 0.018676, -0.0042992, -0.0031099, 0.0057462, -0.0054059, 0.0025251, -0.00057374, 3.429e-05, 4.7653e-06),
    8: (-4.51267, -0.12456, 0.17786, -0.17947, 0.12056, -0.054564, 0.016129, -0.0029321, 0.00029012, -1.1433e-05),
    9: (0.150779, -0.16237, 0.23117, -0.22432, 0.15612, -0.075069, 0.024239, -0.0049862, 0.00058896, -3.036e-05),
    10: (89.8769, -0.075471, 0.07059, -0.048671, 0.026994, -0.010577, 0.002811, -0.00048032, 4.757e-05, -2.078e-06),
    11: (-1.31032, -0.014959, 0.0028684, -0.00090556, 0.00020585, -3.0295e-05, 2.8249e-06, -1.6136e-07, 5.1579e-09, -7.0068e-11),
    12: (5.53473, -0.016816, 0.0034522, -0.0011171, 0.00023498, -3.0389e-05, 2.4352e-06, -1.1858e-07, 3.2109e-09, -3.6766e-11),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (16.724, 0.625, 1.6936),  # 1
    (2.554, 2.663, None),
    (-2.078, 0.755, 1.5444),
    (-6.349, 0.091, None),
    (5.386, 1.034, 1.8017),  # 5
    (-6.838, 1.318, None),
    (5.975, 1.848, 1.5444),
    (-2.289, 0.124, None),
    (-3.294, 0.68, 1.67),
    (30.994, 2.684, None),  # 10
    (4.519, 1.831, 1.5444),
    (10.545, 0.245, None),
    (0.0, 0.3, 1.5168),
    (0.0, 0.508, None),  # 14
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
