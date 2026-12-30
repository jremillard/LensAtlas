"""Wide-angle lens, 6 elements, 3.209 mm, f/2.54. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.16  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (2.4138, -0.011642, -0.070369, 0.14637, -0.33647, 0.53238, -0.51232, 0.29708, -0.096613, 0.0135),
    2: (1.3428, 0.048545, -0.21424, 1.0676, -4.0897, 9.9054, -14.792, 13.315, -6.5273, 1.304),
    3: (-30.4628, 0.039667, -0.097466, -0.5928, 3.5095, -10.366, 18.874, -21.001, 13.073, -3.4802),
    4: (-2.1756, 0.12814, -0.70902, 2.483, -7.334, 15.803, -20.484, 11.792, 1.9451, -3.8766),
    6: (-5.3719, 0.13716, -0.47482, 0.72357, 2.4458, -19.6, 59.726, -99.302, 88.438, -33.048),
    7: (0.9001, -0.074363, 0.43769, -1.654, 3.464, -3.329, -1.0028, 6.343, -6.3637, 2.2091),
    8: (95.0, -0.24623, 0.86369, -2.8945, 7.0631, -12.135, 14.821, -12.222, 6.0471, -1.3578),
    9: (-1.6134, -0.14904, 0.46674, -0.92363, 1.4222, -1.6098, 1.3941, -0.92171, 0.40505, -0.085077),
    10: (-78.0788, -0.057055, 0.015452, 0.0060964, -0.031315, 0.06724, -0.069021, 0.044062, -0.016713, 0.002741),
    11: (-1.2123, -0.010163, -0.10738, 0.25265, -0.4172, 0.49905, -0.40703, 0.21407, -0.063055, 0.0077016),
    12: (0.8884, -0.31047, 0.21264, 0.050478, -0.20406, 0.18904, -0.094437, 0.028147, -0.00486, 0.00038599),
    13: (-10.751, -0.19348, 0.17833, -0.11779, 0.054773, -0.017875, 0.0039914, -0.00058021, 4.9504e-05, -1.8843e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.5681, 0.24, 1.546),  # 1
    (1.9096, 0.4584, None),
    (-4.3769, 0.313, 1.645),
    (-4.5557, 0.05, None),
    (0.0, 0.05, None),  # 5
    (1.9395, 0.7773, 1.546),
    (-1.8767, 0.05, None),
    (-86.8125, 0.24, 1.645),
    (2.2477, 0.4326, None),
    (21.08, 0.8416, 1.536),  # 10
    (-1.5628, 0.4795, None),
    (-2.282, 0.35, 1.546),
    (1.8957, 0.3055, None),
    (0.0, 0.212, 1.517),
    (0.0, 0.4002, None),  # 15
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
