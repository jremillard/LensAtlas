"""Miniature camera lens, 6 elements, 4.087 mm, f/2.04. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 0.2  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16, A17, A18, A19, A20
    3: (0.1628, 0.0, -0.0048659, 0.0, 0.0132146, 0.0, -0.0367945, 0.0, 0.0267131, 0.0, -0.0020735, 0.0, -0.0099283, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (10.0, 0.0, -0.0209606, 0.0, 0.0193505, 0.0, -0.0031148, 0.0, -0.0270219, 0.0, 0.0121655, 0.0, -0.0059624, 0.0, 5.51914e-06, 0.0, 5.803e-07, 0.0, 0.0),
    5: (-10.0, 0.0, -0.0220114, 0.0, 0.0483575, 0.0, -0.0396278, 0.0, 0.0945418, 0.0, -0.141545, 0.0, 0.101735, 0.0, -0.0290403, 0.0, 0.0, 0.0, 0.0),
    6: (-20.0, 0.0, 0.0745178, 0.0, 0.0921614, 0.0, -0.638556, 0.0, 1.85991, 0.0, -2.73398, 0.0, 2.05419, 0.0, -0.613763, 0.0, 0.0, 0.0, 0.0),
    7: (-10.0, 0.0, -0.024134, 0.0, -0.0310087, 0.0, -0.0297868, 0.0, 0.0618348, 0.0, -0.111968, 0.0, 0.0788884, 0.0, -0.00566499, 0.0, 0.0, 0.0, 0.0),
    8: (10.0, 0.0, -0.0768794, 0.0, 0.0124016, 0.0, 0.0403982, 0.0, -0.144296, 0.0, 0.079818, 0.0, 0.00970643, 0.0, -0.0100559, 0.0, 0.0, 0.0, 0.0),
    9: (-10.0, 0.00441864, -0.134331, -0.210785, 0.318253, 0.0452705, -0.147077, -0.0764745, 0.0173034, 0.0474173, 0.00929146, 0.00207558, -0.000270992, -0.0156437, -0.0085484, 0.0086516, 0.0112682, 0.00579688, -0.0104125),
    10: (7.3733, 0.043871, -0.231391, 0.05668, 0.0424191, 0.0176173, -0.0230564, -0.00448255, -0.0104531, 0.0024289, 0.000672933, 0.00136189, 0.00426862, 0.00151845, -0.000440505, -0.00120385, -0.000904344, -4.69784e-05, 0.000383496),
    11: (-10.0, -0.0154393, 0.0691055, -0.121074, 0.020562, 0.029939, 0.00392237, -0.0115951, -0.00281381, 0.0027798, -0.00235478, 0.00165527, -0.00114902, 0.000653063, 0.0002798, -4.69797e-05, -0.000158494, -2.00211e-05, 3.39581e-05),
    12: (-10.0, -0.100464, 0.0240486, -0.00779198, -0.0171598, 0.0134059, 0.0104849, -0.00211968, -0.00274017, -0.000541162, -7.40044e-05, 0.000346075, 8.01333e-05, -5.43975e-05, -3.23396e-06, 1.08593e-06, 7.50609e-07, -1.85583e-07, -7.24628e-08),
    13: (-0.6495, -0.0616964, -0.378596, 0.158862, 0.0356669, -0.00515966, -0.0114001, 0.000480217, 0.00129283, 2.41309e-05, -0.000111053, 1.63253e-06, 5.45419e-06, -6.57496e-07, 1.15973e-08, 1.13287e-09, -1.24697e-09, -1.57686e-10, 9.03549e-11),
    14: (-4.0636, 0.00439242, -0.185347, 0.100897, 0.0277047, -0.0381407, 0.00844647, 0.000195678, 0.000219223, 4.94382e-05, -0.000119188, -2.76086e-06, 1.23641e-05, -3.43469e-07, -3.76097e-07, -4.13664e-09, 2.15603e-11, 3.73175e-10, 2.14682e-10),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.29, None),  # 1
    (0.0, -0.29, None),
    (1.7219, 0.604, 1.543),
    (17.4305, 0.03, None),
    (7.3719, 0.217, 1.65),  # 5
    (3.0671, 0.37, None),
    (-60.5436, 0.4, 1.543),
    (-34.4443, 0.105, None),
    (7.5087, 0.31, 1.635),
    (5.8042, 0.377, None),  # 10
    (-100.0, 0.725, 1.534),
    (-2.8342, 0.373, None),
    (2.1506, 0.592, 1.534),
    (1.0567, 0.679, None),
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
