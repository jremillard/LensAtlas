"""Wide-angle lens, 6 elements, 1.72 mm, f/2.06. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 0.086  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20, A22, A24, A26, A28, A30
    1: (-0.993459, 1.05031817, -1.84483575, 2.66092881, -2.90849511, 2.34665724, -1.38283356, 0.590152867, -0.179787153, 0.0380308898, -0.00529960118, 0.000437020313, -1.6142935e-05, 0.0, 0.0),
    2: (-6.922, 1.76674525, -4.97139555, 21.4590335, -125.392387, 606.920655, -2068.26781, 4912.07965, -8220.54039, 9744.95074, -8127.92439, 4659.73507, -1746.52354, 385.092712, -37.8560305),
    4: (3.18875, 1.01566452, -5.21730292, 23.1519351, -77.4794397, 183.85468, -292.111926, 293.532212, -167.669832, 41.1573144, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (1.74961, 0.248478656, -0.846482109, 3.96827074, 3.81707406, -90.6198856, 374.069685, -740.170532, 722.545997, -278.231577, 0.0, 0.0, 0.0, 0.0, 0.0),
    7: (0.509053, -0.00252938139, 2.16194744, -49.7884119, 755.267909, -8355.94707, 67039.1927, -376233.664, 1413788.45, -3358063.3, 4535588.25, -2647189.97, 0.0, 0.0, 0.0),
    8: (2.7041, 0.230095989, -11.8047061, 139.488046, -1060.20106, 5462.95974, -19385.1509, 47511.5225, -79435.0542, 86943.2409, -56339.1985, 16401.0797, 0.0, 0.0, 0.0),
    10: (-3.75277, 0.384690878, -15.1987767, 123.344421, -596.505506, 1826.41062, -3428.04173, 3439.64446, -864.218931, -1360.50892, 907.11161, 0.0, 0.0, 0.0, 0.0),
    11: (-12.3651, 3.48993242, -32.8734207, 173.565881, -606.162819, 1466.25008, -2490.49617, 2957.71995, -2401.4946, 1268.19589, -391.714893, 53.5712989, 0.0, 0.0, 0.0),
    12: (0.0396061, 4.88702439, -35.9789437, 171.143296, -562.616803, 1324.41083, -2272.85923, 2862.39949, -2636.94044, 1752.09432, -815.541459, 251.790586, -46.2286118, 3.81431991, 0.0),
    13: (-1.19787, -0.00548964163, 0.797321852, -3.89754737, 12.238577, -26.1491697, 39.9494173, -44.3540581, 35.5013145, -19.9697322, 7.54569096, -1.75659226, 0.2005486, 0.000318333959, -0.0016755639),
    14: (-1.00353, -0.802201064, 1.13824616, -2.66008122, 5.74451136, -8.96008101, 9.79448525, -7.57158847, 4.17263918, -1.64014186, 0.455440747, -0.0871756834, 0.0109364665, -0.00080913203, 2.67574264e-05),
    15: (-1.01145, -1.01290768, 1.32133557, -1.66156659, 1.78506809, -1.52177925, 0.988280967, -0.479631332, 0.172016002, -0.0450589238, 0.00846512504, -0.00110538942, 9.48511177e-05, -4.78788915e-06, 1.07241108e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-1.0822, 0.45, 1.534),  # 1
    (-1.7746, 0.542, None),
    (0.0, -0.37, None),
    (2.662, 0.405, 1.686),
    (2.2438, 0.371, None),  # 5
    (0.0, -0.043, None),
    (2.4667, 0.83, 1.544),
    (-1.7325, -0.276, None),
    (0.0, 0.36, None),
    (-2.1417, 0.26, 1.728),  # 10
    (-2.3357, 0.044, None),
    (-1.6921, 0.704, 1.544),
    (-1.2004, 0.094, None),
    (0.7948, 0.36, 1.544),
    (0.6133, 0.7, None),  # 15
    (0.0, 0.21, 1.517),
    (0.0, 0.447, None),  # 17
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
radius, thickness, index = ROWS[0]
out["f_element1"] = focal_length(build([(radius, thickness, index), (ROWS[1][0], 0.0, None)], first=1))
radius, thickness, index = ROWS[3]
out["f_element2"] = focal_length(build([(radius, thickness, index), (ROWS[4][0], 0.0, None)], first=4))
radius, thickness, index = ROWS[6]
out["f_element3"] = focal_length(build([(radius, thickness, index), (ROWS[7][0], 0.0, None)], first=7))
radius, thickness, index = ROWS[9]
out["f_element4"] = focal_length(build([(radius, thickness, index), (ROWS[10][0], 0.0, None)], first=10))
radius, thickness, index = ROWS[11]
out["f_element5"] = focal_length(build([(radius, thickness, index), (ROWS[12][0], 0.0, None)], first=12))
radius, thickness, index = ROWS[13]
out["f_element6"] = focal_length(build([(radius, thickness, index), (ROWS[14][0], 0.0, None)], first=14))
print(json.dumps(out))
