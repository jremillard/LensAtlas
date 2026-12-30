"""Miniature camera lens, 6 elements, 4.093 mm, f/2.04. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 0.2  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16, A17, A18, A19, A20
    3: (0.3065, 0.0, -0.0070582, 0.0, 0.00352526, 0.0, -0.015387, 0.0, 0.000886155, 0.0, 0.00776848, 0.0, -0.0099278, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (10.0, 0.0, -0.0638476, 0.0, 0.0338013, 0.0, 0.00956132, 0.0, -0.0302009, 0.0, 0.0121634, 0.0, -0.0059645, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (-10.0, 0.0, -0.0521529, 0.0, 0.0605544, 0.0, -0.0265002, 0.0, 0.0953445, 0.0, -0.141543, 0.0, 0.101738, 0.0, -0.0290373, 0.0, 0.0, 0.0, 0.0),
    6: (-20.0, 0.0, 0.0520935, 0.0, 0.119997, 0.0, -0.657786, 0.0, 1.86966, 0.0, -2.73399, 0.0, 2.05418, 0.0, -0.613772, 0.0, 0.0, 0.0, 0.0),
    7: (-10.0, 0.0, -0.0227788, 0.0, -0.0683264, 0.0, 0.0152911, 0.0, 0.0257048, 0.0, -0.111962, 0.0, 0.0788946, 0.0, -0.0058657, 0.0, 0.0, 0.0, 0.0),
    8: (10.0, 0.0, -0.0275904, 0.0, -0.0517803, 0.0, 0.0637321, 0.0, -0.135951, 0.0, 0.0692637, 0.0, 0.00970527, 0.0, -0.0100568, 0.0, 0.0, 0.0, 0.0),
    9: (-10.0, -0.0277597, -0.0632365, -0.211496, 0.30527, 0.0417223, -0.145897, -0.075429, 0.0177049, 0.0480121, 0.00983497, 0.00274373, 0.000350386, -0.0159145, -0.00963336, 0.00745056, 0.010651, 0.00616262, -0.00963601),
    10: (9.5075, -0.0176152, -0.218159, 0.0756574, 0.047251, 0.0168021, -0.0248059, -0.00529486, -0.0106246, 0.00243855, 0.000790291, 0.00138992, 0.00425899, 0.00151617, -0.000446098, -0.00120674, -0.000894374, -4.75113e-05, 0.000378949),
    11: (-10.0, -0.0549318, 0.0495781, -0.102631, 0.0257047, 0.0250759, 0.00137128, -0.0115023, -0.00215309, 0.00333468, -0.00216573, 0.00163743, -0.00121665, 0.000603104, 0.000250447, -5.83607e-05, -0.000159892, -1.71562e-05, 3.7964e-05),
    12: (-10.0, -0.118381, 0.0763203, -0.0137179, -0.0331616, 0.0110495, 0.0124318, -0.00118266, -0.00262945, -0.000543922, -0.00011046, 0.00033177, 7.51857e-05, -5.59552e-05, -3.32761e-06, 1.36735e-06, 9.16569e-07, -1.33993e-07, -4.42119e-08),
    13: (-0.447771547, -0.124821, -0.362666, 0.162783, 0.0358272, -0.00533654, -0.0114808, 0.000455376, 0.00128684, 2.31832e-05, -0.000111033, 1.74808e-06, 5.51252e-06, -6.35391e-07, 1.82722e-08, 2.56254e-09, -1.23786e-09, -3.81043e-10, -7.32806e-11),
    14: (-4.924786173, 0.000567783, -0.18814, 0.103969, 0.0275572, -0.0383354, 0.00841226, 0.000197094, 0.00022075, 5.01621e-05, -0.000119023, -2.77411e-06, 1.23503e-05, -3.48938e-07, -3.77619e-07, -4.44509e-09, 3.45289e-11, 4.13092e-10, 2.34738e-10),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.29, None),  # 1
    (0.0, -0.29, None),
    (1.708, 0.5971, 1.543),
    (8.9786, 0.0301, None),
    (7.131, 0.21, 1.65),  # 5
    (3.5792, 0.3704, None),
    (-100.0, 0.4041, 1.543),
    (-9.0, 0.1875, None),
    (-100.0, 0.3035, 1.635),
    (6.0, 0.315, None),  # 10
    (4.7618, 0.8564, 1.534),
    (-5.0212, 0.3803, None),
    (2.2802, 0.5171, 1.534),
    (1.0763, 0.6223, None),
    (0.0, 0.11, 1.514),  # 15
    (0.0, 0.21, None),  # 16
]


def build(table, distance=1e10, first=1):
    """first: number of the first row in the lens."""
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
        if first + i - 1 in ASPHERES:
            conic, *terms = ASPHERES[first + i - 1]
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
radius, thickness, index = ROWS[4]
out["f_element2"] = focal_length(build([(radius, thickness, index), (ROWS[5][0], 0.0, None)], first=5))
radius, thickness, index = ROWS[8]
out["f_element4"] = focal_length(build([(radius, thickness, index), (ROWS[9][0], 0.0, None)], first=9))
radius, thickness, index = ROWS[12]
out["f_element6"] = focal_length(build([(radius, thickness, index), (ROWS[13][0], 0.0, None)], first=13))
print(json.dumps(out))
