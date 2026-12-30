"""Miniature camera lens, 5 elements, 8.5 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.42  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (0.0054192, -0.00096598, 0.00076006, -0.0014451, 0.0024674, -0.0019225, 0.00081683, -0.00014273, -2.1759e-06, 3.8162e-06),
    2: (-151.76, 0.011006, 0.051018, -0.15071, 0.24837, -0.25302, 0.16204, -0.063077, 0.013624, -0.0012503),
    3: (-53.669, -0.0095593, 0.06915, -0.16602, 0.30215, -0.38177, 0.30662, -0.14967, 0.040753, -0.0048988),
    4: (1.7309, -0.13908, 0.2163, -0.71461, 1.9982, -3.6231, 4.1546, -2.9125, 1.1383, -0.1915),
    5: (1.1663, 0.046232, 0.054561, -0.0013466, -0.043671, 0.11415, -0.13565, 0.08886, -0.03036, 0.0037527),
    6: (-9325400.0, 0.087718, 0.04246, 0.034104, -0.17927, 0.3311, -0.36459, 0.23232, -0.077398, 0.010377),
    7: (-26.924, -0.037424, 0.053063, -0.075832, 0.058206, -0.026297, 0.0072422, -0.0012011, 0.00011099, -4.4951e-06),
    8: (1.5303, -0.092496, 0.12981, -0.10324, 0.049422, -0.014892, 0.0028343, -0.00032613, 2.0318e-05, -5.1266e-07),
    9: (4.1896, -0.20186, 0.16656, -0.077202, 0.01912, -0.0020839, -6.9505e-05, 4.3421e-05, -4.2601e-06, 1.4162e-07),
    10: (-4385.3, -0.10372, 0.042947, -0.0022939, -0.0060352, 0.0028412, -0.00063801, 8.061e-05, -5.5187e-06, 1.5978e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.103, 1.134, 1.5444),  # 1
    (-13.55, 0.5, None),
    (5.108, 0.099, 1.67),
    (2.048, 0.252, None),
    (-8.923, 0.367, 1.5444),  # 5
    (-242.748, 2.112, None),
    (-4.183, 0.799, 1.67),
    (-3.93, 0.121, None),
    (-7.912, 0.834, 1.5444),
    (-20.94, 0.295, None),  # 10
    (0.0, 0.248, 1.5168),
    (0.0, 0.966, None),  # 12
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
