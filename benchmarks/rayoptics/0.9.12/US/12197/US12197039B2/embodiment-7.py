"""Miniature camera lens, 8 elements, 7.68 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.38  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (0.0, -0.00027887, 0.0014501, -0.00096306, 0.00029002, -3.6306e-05, -1.755e-06, 4.7216e-07, -4.4864e-08, 0.0),
    2: (0.0, 0.0060095, -0.011602, 0.007232, -0.0019868, 0.00022647, -6.2212e-06, 0.0, 0.0, 0.0),
    3: (0.0, 0.0069039, -0.010389, 0.0056529, -0.00039508, -0.00043219, 0.00011741, -8.2355e-06, 0.0, 0.0),
    4: (0.0, 0.0060185, -0.0017551, 0.00037019, 0.0013123, -0.00077737, 0.00018602, -1.852e-05, 0.0, 0.0),
    5: (14.0675, -0.0097917, 0.02447, -0.047121, 0.053105, -0.036767, 0.016023, -0.0042577, 0.00063085, -3.9959e-05),
    6: (-0.4726, 0.00040583, -0.012518, 0.029623, -0.037636, 0.028427, -0.013059, 0.0036232, -0.00055947, 3.7415e-05),
    7: (0.0, -0.016047, 0.018168, -0.049497, 0.062693, -0.049052, 0.023922, -0.0071114, 0.0011814, -8.429e-05),
    8: (0.0, 0.013915, -0.059417, 0.078465, -0.069218, 0.039471, -0.014604, 0.0033795, -0.00044246, 2.4933e-05),
    9: (0.0, -0.011155, -0.023882, 0.0263, -0.015487, 0.0059623, -0.0016415, 0.00031981, -3.8444e-05, 2.0485e-06),
    10: (0.0, -0.021661, -0.0028923, 0.0041674, -0.0011979, 4.3811e-05, 4.1125e-05, -8.0422e-06, 5.1185e-07, -6.3287e-09),
    11: (0.0, -0.0072063, 0.0022967, -0.0040531, 0.0024422, -0.00091256, 0.00021654, -3.1568e-05, 2.5438e-06, -8.5404e-08),
    12: (0.0, -0.012293, 0.0028734, -0.0014255, 0.00048669, -0.00011662, 1.9565e-05, -2.0311e-06, 1.1359e-07, -2.5957e-09),
    13: (-5.65, -0.011307, -0.00044616, -0.00043686, 0.000139, -1.7513e-05, 1.1706e-06, -4.2174e-08, 7.3299e-10, -4.1961e-12),
    14: (0.0, 0.0063836, -0.0034475, 0.00020125, 4.4659e-05, -9.166e-06, 7.6218e-07, -3.3818e-08, 7.8412e-10, -7.4667e-12),
    15: (-1.3105, 3.3108e-05, -0.0014162, 0.00031543, -2.8388e-05, 1.4206e-06, -4.2922e-08, 7.814e-10, -7.9113e-12, 3.4242e-14),
    16: (0.0, -0.0097345, 0.0003555, 1.1909e-05, -3.5129e-06, 2.3581e-07, -5.7364e-09, -8.0818e-11, 6.8605e-12, -9.7226e-14),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.7934, 0.8936, 1.547),  # 1
    (8.0171, 0.03, None),
    (7.0158, 0.23, 1.68),
    (4.4178, 0.2951, None),
    (7.8017, 0.4249, 1.547),  # 5
    (13.865, 0.4713, None),
    (-19.1775, 0.61, 1.571),
    (-11.616, 0.1325, None),
    (-20.7488, 0.23, 1.68),
    (-435.5679, 0.6861, None),  # 10
    (-83.8721, 0.5462, 1.571),
    (-9.6356, 0.7603, None),
    (6.6506, 0.5194, 1.547),
    (-91.983, 0.8195, None),
    (-3.6944, 0.23, 1.537),  # 15
    (12.8082, 1.6341, None),
    (0.0, 0.25, 1.517),
    (0.0, 0.03, None),  # 18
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
