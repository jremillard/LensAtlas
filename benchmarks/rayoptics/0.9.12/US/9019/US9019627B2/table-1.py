"""Miniature camera lens, 5 elements, 3.788 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.19  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    2: (0.08592385, 0.000828, 0.027814, -0.04349, 0.042159, 0.027193, -0.05462, 0.020833),
    3: (0.0, 0.065159, -0.04025, 0.045417, -0.02977, -0.00524, 0.0, 0.0),
    4: (0.0, -0.03236, 0.059999, -0.04594, -0.0242, 0.005705, -0.00335, 0.0),
    5: (-0.1483306, -0.07041, 0.134261, -0.06603, -0.01376, 0.041003, -0.01415, 0.010503),
    6: (0.0, -0.08603, 0.004121, -0.00301, -0.00928, 0.014164, 0.001061, 0.0),
    7: (57.92265, -0.08254, -0.00423, 0.004404, -0.01452, 0.006681, 0.000203, 0.000558),
    8: (34.81803, -0.07029, 0.029421, -0.01076, -0.00014, 0.000342, 3.07e-05, 0.0),
    9: (-3.732322, -0.07798, 0.038966, -0.00271, -0.00127, 0.000157, 0.0, 0.0),
    10: (-0.8002928, -0.00639, 0.005213, 0.000367, -0.00013, -4.58e-06, 1.39e-06, 0.0),
    11: (-10.8696, -0.04498, 0.010501, -0.00218, 0.000206, -6e-06, 3.01e-08, 4.54e-09),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.3145444, None),  # 1
    (1.576389, 0.5060648, 1.5441),
    (-19.23017, 0.08299641, None),
    (5.684401, 0.2, 1.6355),
    (1.732757, 0.5446903, None),  # 5
    (61.64659, 0.4338082, 1.5441),
    (-10.83543, 0.5638359, None),
    (-9.246462, 0.5977102, 1.5441),
    (-1.07823, 0.3426267, None),
    (-2.98641, 0.3, 1.5441),  # 10
    (1.488291, 0.22, None),
    (0.0, 0.2, 1.5168),
    (0.0, 0.60816269, None),  # 13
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
# From surface 11, the last one with power.
out["bf"] = focus(lens) + sum(thickness for _, thickness, _ in ROWS[10:-1])
print(json.dumps(out))
