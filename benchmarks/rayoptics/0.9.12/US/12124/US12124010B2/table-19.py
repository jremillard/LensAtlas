"""Wide-angle lens, 6 elements, 1.9 mm, f/2.23. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.094  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20, A22, A24, A26, A28, A30
    1: (0.0008, 0.41452, -0.5903, 0.93404, -1.279, 1.3564, -1.0746, 0.63122, -0.27438, 0.087818, -0.020414, 0.0033518, -0.00036847, 2.4335e-05, -7.2994e-07),
    2: (0.1003, 0.45301, 0.017574, -4.4233, 28.332, -107.82, 275.94, -494.92, 632.57, -577.59, 372.94, -165.86, 48.211, -8.2236, 0.62264),
    3: (-2.6371, 0.060422, -0.36348, 1.4733, -5.5739, 14.235, -23.255, 23.213, -12.8, 2.9681, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (-51.1156, 0.10292, -0.1045, 0.52918, -6.5798, 49.875, -199.51, 445.37, -522.58, 250.63, 0.0, 0.0, 0.0, 0.0, 0.0),
    6: (-18.1035, -0.0055547, 0.79415, -17.215, 203.05, -1497.9, 6831.7, -18714.0, 28114.0, -17757.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    7: (-0.2091, -0.21953, -0.11273, 2.1583, -18.928, 88.578, -257.32, 449.0, -431.9, 175.63, 0.0, 0.0, 0.0, 0.0, 0.0),
    8: (90.0, -0.55145, -1.2571, 21.0, -139.29, 543.79, -1356.1, 2192.2, -2233.2, 1304.6, -332.3, 0.0, 0.0, 0.0, 0.0),
    9: (-0.0809, -0.48066, -0.026582, 3.9811, -13.513, 20.21, -7.2746, -22.305, 39.073, -28.935, 10.68, -1.6058, 0.0, 0.0, 0.0),
    10: (-1.0, 0.10278, -1.6276, 8.627, -29.171, 87.122, -232.7, 485.08, -728.23, 766.63, -557.84, 273.88, -86.31, 15.693, -1.2439),
    11: (-1.1168, 0.35949, -1.4309, 5.1872, -12.561, 20.067, -20.204, 10.916, -0.35948, -3.6805, 2.4532, -0.70301, 0.078734, 0.0, 0.0),
    12: (0.1616, -0.30132, -0.72949, 4.7074, -12.05, 19.269, -21.314, 16.939, -9.8131, 4.1487, -1.2656, 0.27114, -0.038684, 0.0032986, -0.00012711),
    13: (-0.989, -1.2977, 2.3619, -3.408, 3.7011, -2.9982, 1.8095, -0.81404, 0.27254, -0.067433, 0.012137, -0.0015426, 0.00013105, -6.6721e-06, 1.5381e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-2.3152, 0.4889, 1.55),  # 1
    (7.8, 0.5473, None),
    (2.1746, 0.4906, 1.62),
    (4.4136, 0.2455, None),
    (0.0, -0.0191, None),  # 5
    (4.1411, 0.5856, 1.55),
    (-2.0262, 0.27, None),
    (15.0114, 0.27, 1.68),
    (2.6632, 0.1046, None),
    (-7.474, 0.9635, 1.54),  # 10
    (-0.759, 0.0328, None),
    (2.2674, 0.5661, 1.65),
    (0.7304, 0.5099, None),
    (0.0, 0.21, 1.52),
    (0.0, 0.5203, None),  # 15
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
