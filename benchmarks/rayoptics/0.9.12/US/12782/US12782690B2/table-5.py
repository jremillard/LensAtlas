"""Wide-angle lens, 7 elements, 1.746 mm, f/1.43. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.087  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20, A22, A24, A26, A28, A30
    4: (-0.89485, -0.047254, 0.0089436, -0.08278, 0.070829, -0.033328, 0.011412, -0.003096, 0.00063966, -9.1478e-05, 7.9267e-06, -2.9918e-07, -5.7467e-09, 6.2845e-10, -3.6839e-14),
    5: (-4.4956, 1.5029, -4.5326, 12.392, -27.171, 44.493, -53.657, 47.652, -31.149, 14.888, -5.116, 1.2239, -0.19207, 0.017591, -0.00070092),
    6: (4.8705, 0.031389, 0.30861, -1.7889, 7.1284, -19.368, 37.201, -51.528, 51.914, -37.998, 19.96, -7.3191, 1.776, -0.25587, 0.016545),
    7: (40.948, 0.082469, -0.094967, 0.53154, -0.79757, -2.0362, 12.643, -28.318, 35.38, -25.905, 10.403, -1.772, 8.3207e-06, 7.9064e-05, 0.00014473),
    10: (-3.0507, 0.0055889, -0.0051501, 0.0044303, -0.0024707, 0.00077978, -9.1535e-05, -1.7268e-05, 6.0592e-06, -4.8462e-07, 0.0, 0.0, 0.0, 0.0, 0.0),
    11: (-90.465, -0.18348, 0.011623, 0.12178, -0.1087, 0.04679, -0.011543, 0.0016396, -0.00012204, 3.5484e-06, 0.0, 0.0, 0.0, 0.0, 0.0),
    12: (-67.023, -0.2045, 0.063613, 0.075844, -0.085394, 0.039655, -0.010342, 0.0015659, -0.00012738, 4.249e-06, 0.0, 0.0, 0.0, 0.0, 0.0),
    13: (-25.068, -0.080807, 0.093484, -0.06375, 0.030852, -0.010355, 0.0022914, -0.00031575, 2.4464e-05, -8.125e-07, 0.0, 0.0, 0.0, 0.0, 0.0),
    14: (-6.0976, -0.0035269, 0.013248, -0.010018, 0.0041406, -0.0010779, 0.00018744, -2.1502e-05, 1.451e-06, -4.2544e-08, 0.0, 0.0, 0.0, 0.0, 0.0),
    15: (-381.91, 0.030412, -0.010927, 0.0073455, -0.0047957, 0.0017248, -0.00034262, 3.7944e-05, -2.1991e-06, 5.2027e-08, 0.0, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -4.161, None),  # 1
    (8.225, 0.713, 1.8707),
    (2.758, 0.743, None),
    (0.98, 0.47, 1.5346),
    (0.655, 0.932, None),  # 5
    (3.97, 0.812, 1.6613),
    (7.729, 0.694, None),
    (-18.009, 1.682, 1.5928),
    (-1.981, 0.05, None),
    (3.981, 1.893, 1.5444),  # 10
    (-4.628, 0.03, None),
    (-4.762, 0.617, 1.661),
    (2.885, 0.284, None),
    (1.764, 1.393, 1.5444),
    (-76.588, 0.356, None),  # 15
    (0.0, 0.21, 1.5168),
    (0.0, 0.483, None),  # 17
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
radius, thickness, index = ROWS[1]
out["f_element1"] = focal_length(build([(radius, thickness, index), (ROWS[2][0], 0.0, None)], first=2))
radius, thickness, index = ROWS[3]
out["f_element2"] = focal_length(build([(radius, thickness, index), (ROWS[4][0], 0.0, None)], first=4))
radius, thickness, index = ROWS[5]
out["f_element3"] = focal_length(build([(radius, thickness, index), (ROWS[6][0], 0.0, None)], first=6))
radius, thickness, index = ROWS[7]
out["f_element4"] = focal_length(build([(radius, thickness, index), (ROWS[8][0], 0.0, None)], first=8))
radius, thickness, index = ROWS[9]
out["f_element5"] = focal_length(build([(radius, thickness, index), (ROWS[10][0], 0.0, None)], first=10))
radius, thickness, index = ROWS[11]
out["f_element6"] = focal_length(build([(radius, thickness, index), (ROWS[12][0], 0.0, None)], first=12))
radius, thickness, index = ROWS[13]
out["f_element7"] = focal_length(build([(radius, thickness, index), (ROWS[14][0], 0.0, None)], first=14))
print(json.dumps(out))
