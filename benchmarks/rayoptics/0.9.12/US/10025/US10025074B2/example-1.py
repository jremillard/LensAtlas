"""Miniature camera lens, 6 elements, 4.078 mm, f/2.04. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 0.2  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16, A17, A18, A19, A20
    3: (0.1854, 0.0, -0.00491905, 0.0, 0.00854321, 0.0, -0.0281149, 0.0, 0.0150152, 0.0, 0.00210166, 0.0, -0.0099283, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (10.0, 0.0, -0.0389198, 0.0, 0.0232519, 0.0, 0.006337, 0.0, -0.031147, 0.0, 0.0121655, 0.0, -0.0059624, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (-10.0, 0.0, -0.0324834, 0.0, 0.055061, 0.0, -0.0259107, 0.0, 0.0904787, 0.0, -0.141545, 0.0, 0.101735, 0.0, -0.0290403, 0.0, 0.0, 0.0, 0.0),
    6: (-20.0, 0.0, 0.075354, 0.0, 0.097621, 0.0, -0.63332, 0.0, 1.86224, 0.0, -2.73398, 0.0, 2.05419, 0.0, -0.613763, 0.0, 0.0, 0.0, 0.0),
    7: (-10.0, 0.0, -0.0222707, 0.0, -0.0455018, 0.0, -0.0014098, 0.0, 0.0449516, 0.0, -0.111968, 0.0, 0.0788884, 0.0, -0.00566499, 0.0, 0.0, 0.0, 0.0),
    8: (10.0, 0.0, -0.070004, 0.0, 0.0028097, 0.0, 0.0480551, 0.0, -0.141403, 0.0, 0.0752715, 0.0, 0.00970642, 0.0, -0.0100559, 0.0, 0.0, 0.0, 0.0),
    9: (-10.0, -0.0130856, -0.128097, -0.215121, 0.323619, 0.0526506, -0.143381, -0.076409, 0.0157153, 0.045926, 0.00837891, 0.00161446, -0.00029421, -0.0155504, -0.00848047, 0.00872838, 0.0111889, 0.00579253, -0.0102873),
    10: (6.9302, 0.017015, -0.239961, 0.0662364, 0.0480865, 0.0194121, -0.0226108, -0.00451467, -0.010624, 0.00222176, 0.000489549, 0.00126199, 0.00422124, 0.00149329, -0.000431687, -0.00119841, -0.000892957, -4.14969e-05, 0.000379747),
    11: (-6.0808, -0.0260402, 0.0687895, -0.121795, 0.0218297, 0.028588, 0.00349684, -0.011254, -0.00249101, 0.00299706, -0.00227216, 0.00163351, -0.00118608, 0.000627788, 0.000261491, -5.57477e-05, -0.000159742, -1.85844e-05, 3.6391e-05),
    12: (-10.0, -0.0781351, 0.0287084, -0.00838635, -0.023013, 0.0119549, 0.0107275, -0.00183035, -0.00261353, -0.000474795, -6.27555e-05, 0.000340627, 7.47762e-05, -5.6715e-05, -4.23616e-06, 7.93983e-07, 7.76129e-07, -1.01528e-07, 7.03531e-09),
    13: (-0.53270629, -0.0722126, -0.368533, 0.159454, 0.0354963, -0.00521882, -0.0114167, 0.000477335, 0.00129271, 2.43223e-05, -0.000110982, 1.66015e-06, 5.46284e-06, -6.55294e-07, 1.17427e-08, 1.09989e-09, -1.27282e-09, -1.78785e-10, 8.82465e-11),
    14: (-4.470897391, 0.00284679, -0.187579, 0.103387, 0.0274824, -0.0382901, 0.00843315, 0.000200284, 0.000221149, 4.97873e-05, -0.000119196, -2.78027e-06, 1.23514e-05, -3.48218e-07, -3.77253e-07, -4.16696e-09, 4.33598e-11, 3.94055e-10, 2.25099e-10),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.29, None),  # 1
    (0.0, -0.29, None),
    (1.7002, 0.5985, 1.543),
    (10.9362, 0.03, None),
    (6.6683, 0.217, 1.65),  # 5
    (3.1229, 0.3583, None),
    (26.875, 0.4, 1.543),
    (-101.0092, 0.1477, None),
    (9.8122, 0.3053, 1.635),
    (5.4776, 0.384, None),  # 10
    (11.7603, 0.9403, 1.534),
    (-2.5797, 0.2817, None),
    (2.6841, 0.5, 1.534),
    (1.0355, 0.6553, None),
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
