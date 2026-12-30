"""Wide-angle lens, 7 elements, 1.79 mm, f/1.84. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 0.089  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    5: (97.5736, -0.0005332334, -7.896912e-05, 1.799208e-06, -7.607276e-09, 1.345735e-10, -5.991538e-11, 0.0, 0.0, 0.0),
    6: (0.243147, 0.0006222909, -7.286737e-05, 6.174445e-06, -2.797847e-07, 1.790042e-09, 4.987432e-10, -2.366013e-11, 3.527298e-13, 0.0),
    11: (-0.403455, 0.003436805, 5.625614e-05, 0.0004921472, -0.0003067723, 0.0001015669, -1.128237e-05, 0.0, 0.0, 0.0),
    12: (-0.548941, 0.03278697, -0.01265497, 0.004431935, -0.0009676028, 0.0001128722, -5.509822e-06, 0.0, 0.0, 0.0),
    13: (-4.92804e+31, -0.01800967, -0.005140022, 0.01040069, -0.008329216, 0.003631925, -0.0008238366, 7.441301e-05, 0.0, 0.0),
    14: (-0.0720448, -0.0644132, 0.01581231, 0.003394802, -0.009999631, 0.007464074, -0.003200748, 0.000833489, -0.0001222388, 7.629394e-06),
    15: (-1.54656, -0.007619203, 0.001636856, 0.001468763, -0.001507074, 0.0007551572, -0.0002480293, 5.329316e-05, -4.879726e-06, 0.0),
    16: (0.0359354, -0.001823861, -0.002069166, 0.001796267, -0.0008726363, 0.0001321564, 0.0001029973, -5.171388e-05, 7.565029e-06, 0.0),
    17: (4.77591, -0.01301186, -0.008543902, -0.001186984, 0.005458328, -0.004047966, 0.001603541, -0.000367883, 4.663691e-05, -2.56754e-06),
    18: (-7922670000000.0, -0.0002844908, -0.01216119, 0.005352252, -0.001444339, 0.0002472642, -2.42433e-05, 9.808222e-07, 2.464625e-08, -2.796694e-09),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (15.7654, 1.11, 1.904),  # 1
    (6.0205, 4.173, None),
    (25.6376, 0.782, 1.85),
    (4.8011, 3.004, None),
    (-44.2033, 3.5, 1.639),  # 5
    (-6.6589, -1.3, None),
    (0.0, 1.35, None),
    (0.0, 8.83, 1.762),
    (0.0, 0.432, None),
    (0.0, -0.382, None),  # 10
    (3.1826, 1.035, 1.54),
    (-4.3536, 0.463, None),
    (-1339.0325, 0.365, 1.669),
    (2.1545, 0.209, None),
    (4.2819, 1.015, 1.562),  # 15
    (-4.4374, 1.318, None),
    (-5.3676, 0.67, 1.614),
    (-42.8625, 0.5, None),
    (0.0, 0.3, 1.517),
    (0.0, 0.716, None),  # 20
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
radius, thickness, index = ROWS[2]
out["f_element2"] = focal_length(build([(radius, thickness, index), (ROWS[3][0], 0.0, None)], first=3))
radius, thickness, index = ROWS[4]
out["f_element3"] = focal_length(build([(radius, thickness, index), (ROWS[5][0], 0.0, None)], first=5))
radius, thickness, index = ROWS[7]
out["f_element4"] = focal_length(build([(radius, thickness, index), (ROWS[8][0], 0.0, None)], first=8))
radius, thickness, index = ROWS[10]
out["f_element5"] = focal_length(build([(radius, thickness, index), (ROWS[11][0], 0.0, None)], first=11))
radius, thickness, index = ROWS[12]
out["f_element6"] = focal_length(build([(radius, thickness, index), (ROWS[13][0], 0.0, None)], first=13))
radius, thickness, index = ROWS[14]
out["f_element7"] = focal_length(build([(radius, thickness, index), (ROWS[15][0], 0.0, None)], first=15))
print(json.dumps(out))
