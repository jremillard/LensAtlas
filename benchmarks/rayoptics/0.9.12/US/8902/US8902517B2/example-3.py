"""Miniature camera lens, 5 elements, 3.138 mm, f/2.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.16  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16
    1: (-2.000009, 0.0, 0.04859194, 0.0, -0.009132836, 0.0, 0.0004261141, 0.0, -0.0001176324, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    2: (-0.99999495, 0.0, 0.0409916, 0.0, 0.00778577, 0.0, -0.007671749, 0.0, 0.0009044472, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    3: (-0.109618, -0.01040387, 0.01565921, -0.07263646, 0.04001743, 0.0331321, -0.01129072, -0.01185513, -0.002649476, -0.01164522, -0.01050538, 0.006437395, 0.0113243, 0.005042392, -0.01164085),
    4: (-1.000009, 0.00193875, -0.07728788, 0.08722581, 0.03647823, -0.1269128, -0.08969037, -0.009844025, 0.1044432, 0.2133982, 0.3198343, -0.7481527, -0.3607263, 0.607218, 0.0),
    6: (-0.7980792, 0.0, -0.1483083, 0.0, -0.0505237, 0.0, 0.3828937, 0.0, -0.3357953, 0.0, -8.73295, 0.0, 28.46775, 0.0, -25.65173),
    7: (-0.603874, 0.0, -0.4373704, 0.0, 0.3643191, 0.0, -0.2390382, 0.0, 0.04157279, 0.0, 0.06038151, 0.0, -0.3094079, 0.0, 0.2538462),
    8: (-0.6111594, 0.0, -0.2772613, 0.0, 0.2350772, 0.0, -0.1769319, 0.0, 0.0116555, 0.0, 0.05155364, 0.0, -0.0142513, 0.0, -0.008862931),
    9: (-0.96036662, 0.0, 0.04017503, 0.0, -0.04492649, 0.0, 0.002995498, 0.0, 0.00622916, 0.0, -0.001763531, 0.0, -0.001178358, 0.0, 0.000441033),
    10: (-3.646033, 0.0, -0.1407233, 0.0, 0.00996575, 0.0, 0.01039514, 0.0, -0.001749834, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    11: (-2.793116, 0.0, -0.1389301, 0.0, 0.04147431, 0.0, -0.009514833, 0.0, 0.001008236, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-2.4269, 0.38, 1.5304),  # 1
    (-3.2624, 0.2, None),
    (1.625, 0.935, 1.4714),
    (-23.0624, 0.25, None),
    (0.0, 0.352, None),  # 5
    (-1.5473, 0.393, 1.6317),
    (-4.5853, 0.131, None),
    (1.4438, 0.469, 1.5311),
    (4.0213, 0.488, None),
    (1.1842, 0.495, 1.5311),  # 10
    (1.0473, 0.5, None),
    (0.0, 0.15, 1.5168),
    (0.0, 0.431, None),  # 13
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
