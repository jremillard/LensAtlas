"""Miniature camera lens, 5 elements, 3.09 mm, f/2.48. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.15  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20, A22, A24
    2: (-0.79695, 0.012187, 2.0486, -20.219, 140.23, -702.46, 2421.9, -5307.5, 6491.2, -3356.8, 9.9006, -7.3978),
    3: (-83.378, 0.37917, -5.0401, 45.32, -307.98, 1323.4, -3475.4, 5320.1, -4306.4, 1505.6, -14.371, -125.6),
    4: (97.46, -0.063669, 1.8957, -23.865, 218.08, -1283.7, 4936.4, -11844.0, 15978.0, -9051.2, -1.8764, -275.46),
    5: (36.248, 0.038969, 5.0859, -64.848, 537.64, -2569.0, 6955.8, -9234.3, 2549.7, 4511.4, 20.918, -1588.2),
    6: (35.343, -0.14693, -2.2637, 30.734, -212.97, 740.89, -599.85, -4136.2, 13149.0, -12047.0, 120.74, -210.02),
    7: (-14.616, -0.23433, 0.10231, -0.69221, 6.4626, -24.329, 50.33, -54.614, 26.058, -3.4852, 0.092813, 0.4796),
    8: (1.1696, -0.16509, 0.0094838, 0.053412, 0.25792, -0.34783, 0.17213, -0.041245, 0.0057124, -0.00054746, 0.0, 0.0),
    9: (-2.9231, -0.053588, -0.21168, 0.5424, -0.44921, 0.22406, -0.1219, 0.063947, -0.019046, 0.0022057, 0.0, 0.0),
    10: (-10.838, -0.20722, 0.20235, -0.068072, -0.01263, 0.020498, -0.0084065, 0.0017904, -0.00020177, 9.5348e-06, 0.0, 0.0),
    11: (-30.142, -0.085559, -0.002131, 0.053303, -0.056831, 0.031176, -0.010096, 0.0019258, -0.00019887, 8.5488e-06, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.226, None),  # 1
    (0.93, 0.406, 1.545),
    (2.871, 0.043, None),
    (26.54, 0.199, 1.671),
    (6.159, 0.239, None),  # 5
    (-3.62, 0.226, 1.661),
    (-4.394, 0.369, None),
    (-2.525, 0.566, 1.545),
    (-0.838, 0.273, None),
    (-1.346, 0.222, 1.545),  # 10
    (2.171, 0.412, None),
    (0.0, 0.145, 1.517),
    (0.0, 0.3, None),  # 13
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
