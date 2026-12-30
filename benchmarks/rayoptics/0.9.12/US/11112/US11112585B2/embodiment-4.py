"""Miniature camera lens, 6 elements, 3.99 mm, f/1.58. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 0.2  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-0.0146, -0.0067477, 0.037494, -0.11806, 0.23699, -0.31728, 0.27739, -0.15228, 0.04739, -0.0064045),
    2: (-99.0, -0.073915, 0.37606, -1.0274, 1.9235, -2.514, 2.2296, -1.2722, 0.41963, -0.060698),
    3: (-0.977, -0.17138, 0.57533, -1.4219, 2.6899, -3.6466, 3.413, -2.0776, 0.73885, -0.11643),
    4: (-0.2702, -0.10802, 0.18623, 0.18514, -2.0921, 6.3942, -10.617, 10.253, -5.4034, 1.2074),
    5: (76.1151, -0.073524, 0.084458, -0.44967, 1.1804, -1.9425, 1.7697, -0.68553, -0.087327, 0.10779),
    6: (99.0, -0.15869, 0.042668, 0.13659, -0.51225, 0.68022, -0.53751, 0.27964, -0.08531, 0.01024),
    7: (-90.6897, -0.23669, 0.1188, -0.072324, 0.22107, -0.56943, 0.583641, -0.25181, 0.035433, 0.0013755),
    8: (-50.5461, -0.16945, 0.029734, 0.059894, -0.027645, -0.086924, 0.11376, -0.056398, 0.013109, -0.0012224),
    9: (-64.2288, -0.024034, -0.048191, -0.0067236, 0.086577, -0.099652, 0.054117, -0.015789, 0.0024389, -0.00016141),
    10: (-7.7275, -0.10394, 0.13592, -0.19129, 0.17041, -0.08553, 0.025369, -0.0044856, 0.00044153, -1.8781e-05),
    11: (-2.4134, -0.13271, 0.039358, -0.0093007, 0.015104, -0.0090156, 0.0025279, -0.00038065, 3.0046e-05, -9.8253e-07),
    12: (-10.8324, -0.10663, 0.063151, -0.031647, 0.012025, -0.003317, 0.00062901, -7.7517e-05, 5.5859e-06, -1.7714e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.7084, 0.8445, 1.55),  # 1
    (30.3421, 0.0465, None),
    (3.9025, 0.2, 1.67),
    (2.0408, 0.3724, None),
    (40.001, 0.4901, 1.55),  # 5
    (200.0, 0.1273, None),
    (11.9208, 0.313, 1.67),
    (11.7252, 0.2809, None),
    (37.1488, 0.656, 1.55),
    (-1.4643, 0.3279, None),  # 10
    (-3.2042, 0.3627, 1.54),
    (1.7287, 0.206, None),
    (0.0, 0.21, 1.52),
    (0.0, 0.5125, None),  # 14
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
