"""Camera lens, 6 elements, 1.38 mm, f/2.0. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.069  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16, A17, A18, A19, A20
    3: (-1.0, 0.038300528, -0.0012203921, -0.0013342639, -0.0002930606, -3.0697136e-05, 3.7714415e-06, 3.0298547e-06, 1.0247916e-06, 2.3522192e-07, 3.0377619e-08, -5.3078151e-09, -4.5298394e-09, -1.6702149e-09, -3.708376e-10, -2.0657146e-11, 3.8213084e-11, 8.1555895e-12, -1.1452319e-12),
    4: (-1.0, 0.080386138, -0.030984205, 0.023277895, 0.009971309, 0.00036442103, -0.0011873853, -0.00071877181, -0.00029007732, -8.391103e-05, -1.1054129e-05, 6.4658723e-06, 6.4987795e-06, 3.3257377e-06, 1.1299315e-06, 1.2187485e-07, -1.3545855e-07, -9.6552895e-08, 1.7808281e-08),
    5: (-1.0, -0.00033483114, 0.020468558, 0.0025143483, 0.0018796711, 0.00054332978, -0.00034104862, -0.00027491475, -4.3236723e-05, 4.4585419e-05, 3.1191005e-05, 8.5866426e-06, -1.6627707e-06, -3.2222937e-06, -1.9037596e-06, -4.5910144e-07, 1.5048991e-07, 2.1783866e-07, -3.9255842e-08),
    6: (-1.0, -0.00015762733, 0.015962589, 0.012794484, -0.019154762, 0.01241189, 0.020822314, -0.00047699952, -0.019440064, -0.017745559, 0.013102408, -0.018435194, 0.083527067, -0.073097711, -0.033379937, 0.12155611, -0.11001173, 0.040730415, -0.0040146188),
    12: (-1.0, 0.0032297689, -0.0074060853, 0.00056984069, 0.00049705503, 0.00010922267, 1.0909132e-05, -9.6273651e-07, -8.0044142e-07, -3.9501979e-07, -2.223084e-07, -1.5412219e-07, -6.7353491e-08, -1.5631228e-08, 4.3939708e-09, 8.1232698e-09, 3.9200026e-09, -5.3565231e-10, -4.8031671e-10),
    13: (-1.0, -0.002165842, 0.01498016, -0.0016913242, -0.0007759667, 1.4460435e-05, 9.3129201e-05, 3.4470693e-05, 6.3519131e-06, -1.5002912e-06, -1.4117923e-06, -4.9131247e-07, -3.5293605e-08, 7.6053938e-08, 8.3618963e-08, -2.2757698e-08, 9.8934239e-09, -5.8430684e-09, 9.1165409e-10),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (18.33, 1.1, 1.7725),  # 1
    (4.2821, 2.41086, None),
    (-10.9675, 1.04, 1.5339),
    (2.0822, 1.10385, None),
    (3.4282, 2.7, 1.6336),  # 5
    (11.0506, 0.34979, None),
    (0.0, 0.3, None),
    (6.7259, 2.65027, 1.755),
    (-3.2121, 0.2, None),
    (-4.324, 0.8, 1.9229),  # 10
    (0.0, 0.15, None),
    (5.7712, 2.64633, 1.5339),
    (-2.3745, 2.0, None),
    (0.0, 0.55, 1.5168),
    (0.0, 0.37877, None),  # 15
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
radius, thickness, index = ROWS[0]
out["f_element1"] = focal_length(build([(radius, thickness, index), (ROWS[1][0], 0.0, None)], first=1))
radius, thickness, index = ROWS[2]
out["f_element2"] = focal_length(build([(radius, thickness, index), (ROWS[3][0], 0.0, None)], first=3))
radius, thickness, index = ROWS[9]
out["f_element5"] = focal_length(build([(radius, thickness, index), (ROWS[10][0], 0.0, None)], first=10))
# From surface 13, the last one with power, with the plates as thickness / index.
out["bf"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in ROWS[12:-1])
print(json.dumps(out))
