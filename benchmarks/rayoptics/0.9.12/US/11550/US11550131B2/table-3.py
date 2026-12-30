"""Miniature camera lens, 6 elements, 3.69 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.18  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-2.3008, 0.065076, 0.005067, -0.05468, 0.19492, -0.38111, 0.44196, -0.30495, 0.11456, -0.0185),
    2: (1.6816, -0.08281, 0.074241, -0.04531, 0.01783, -0.0357, 0.045341, -0.02797, 0.008732, -0.00138),
    3: (-47.2537, -0.13672, 0.20491, -0.24731, 0.78221, -2.0563, 3.1791, -2.829, 1.3637, -0.2763),
    4: (-4.8908, -0.07619, 0.18578, -0.26488, 0.86557, -1.9526, 2.333, -1.0576, -0.29578, 0.33817),
    5: (81.6701, -0.08159, 0.0304, -0.22969, 0.22588, 0.66169, -2.9644, 4.7868, -3.6859, 1.1378),
    6: (99.0, -0.1013, 0.031071, 0.15381, -0.99495, 2.2048, -2.7463, 2.0979, -0.93762, 0.18865),
    7: (13.9814, -0.18237, 0.14064, 0.39962, -1.5443, 2.691, -2.5531, 1.3252, -0.34799, 0.034787),
    8: (-35.1105, -0.21915, 0.14836, 0.13032, -0.50147, 0.74706, -0.60236, 0.2693, -0.06312, 0.006079),
    9: (0.0, -0.07629, -0.02169, 0.04064, -0.04344, 0.029737, -0.0127, 0.003253, -0.00045, 2.6e-05),
    10: (2.1719, -0.00581, -0.01864, -0.00461, 0.010965, -0.00676, 0.002306, -0.00046, 5.15e-05, -2.4e-06),
    11: (-0.3167, -0.28921, 0.16327, -0.07609, 0.026833, -0.00639, 0.00099, -9.6e-05, 5.36e-06, -1.3e-07),
    12: (-5.5559, -0.13912, 0.080051, -0.03716, 0.01202, -0.00256, 0.000353, -3.1e-05, 1.53e-06, -3.3e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.4204, 0.6563, 1.55),  # 1
    (5.9837, 0.1012, None),
    (6.089, 0.2119, 1.67),
    (2.9261, 0.3113, None),
    (11.1261, 0.3301, 1.55),  # 5
    (-25.8507, 0.1396, None),
    (-4.3407, 0.2791, 1.67),
    (-14.3793, 0.3114, None),
    (2.5963, 0.5443, 1.64),
    (6.214, 0.4032, None),  # 10
    (2.6241, 0.4369, 1.55),
    (1.2744, 0.1978, None),
    (0.0, 0.099, 1.52),
    (0.0, 0.5499, None),  # 14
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
