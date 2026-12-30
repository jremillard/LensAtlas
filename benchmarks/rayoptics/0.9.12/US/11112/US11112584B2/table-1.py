"""Miniature camera lens, 6 elements, 5.07 mm, f/2.64. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.25  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-6.0206, 0.40477, -0.57538, 1.3127, -2.4792, 3.2759, -2.3473, 0.30341, 0.68636, -0.3247),
    2: (-23.437, -0.052103, 0.33678, -2.1998, 10.956, -34.257, 67.225, -80.688, 54.113, -15.556),
    3: (-29.9487, -0.11657, 0.1405, 2.3603, -15.637, 57.094, -131.33, 185.59, -146.98, 49.861),
    4: (-0.4706, -0.064442, 0.99864, -7.2025, 56.292, -278.66, 861.6, -1618.8, 1693.5, -756.17),
    5: (-98.3047, -0.16336, -0.059277, 1.4509, -4.4438, 6.1286, 2.8965, -23.248, 30.447, -13.426),
    6: (-10.6064, -0.13458, 0.11225, 0.17645, -0.43058, 0.61902, -0.27562, -0.73897, 1.0431, -0.38872),
    7: (0.0, -0.043402, -0.21373, 0.50167, -0.67581, 0.58021, -0.30517, 0.095304, -0.016407, 0.001212),
    8: (1.284, 0.26467, -1.1184, 1.9704, -2.0376, 1.2858, -0.49512, 0.11343, -0.014217, 0.00075164),
    9: (-1.9217, 0.53815, -1.5388, 2.5163, -2.6097, 1.6978, -0.68297, 0.16449, -0.021715, 0.0012076),
    10: (-60.7766, 0.082404, 0.052643, -0.27335, 0.3012, -0.18208, 0.067409, -0.015081, 0.0018625, -9.7165e-05),
    11: (-1.1944, -0.088549, 0.32276, -0.48703, 0.38071, -0.17921, 0.052539, -0.0093519, 0.00092371, -3.8832e-05),
    12: (-97.3478, -0.13874, 0.21392, -0.22905, 0.13765, -0.050129, 0.011494, -0.0016399, 0.00013393, -4.7922e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.2377, 0.6562, 1.55),  # 1
    (4.8183, 0.1637, None),
    (9.6149, 0.2265, 1.67),
    (2.6138, 0.3706, None),
    (22.1192, 0.26, 1.55),  # 5
    (23.0039, 0.6711, None),
    (6002.027, 0.5369, 1.64),
    (-4.6663, 0.0812, None),
    (-2.0132, 0.24, 1.55),
    (-3.5332, 0.4181, None),  # 10
    (-4.9715, 0.3317, 1.54),
    (8.6693, 0.1837, None),
    (0.0, 0.21, 1.52),
    (0.0, 0.5184, None),  # 14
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
