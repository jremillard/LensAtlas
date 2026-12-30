"""Miniature camera lens, 6 elements, 5.53 mm, f/1.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.28  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (-0.02705834, -0.01473582, 0.0835646, -0.2547388, 0.459085, -0.5131673, 0.3577414, -0.1515709, 0.0356743, -0.003582881),
    3: (1.083732, -0.05167774, 0.01741097, 0.006007293, 0.01761343, -0.06718636, 0.08155795, -0.05085132, 0.01642124, -0.002183043),
    4: (7.938624, -0.07142347, 0.03826748, 0.05408608, -0.09902729, 0.07465611, -0.02282523, -0.004707927, 0.005578827, -0.001196586),
    5: (0.0, -0.02846864, 0.06569413, -0.1885203, 0.6372562, -1.19142, 1.289727, -0.814008, 0.2792917, -0.04021015),
    6: (0.0, -0.04035621, -0.05755716, 0.189724, -0.3308862, 0.3127736, -0.1578868, 0.03303348, 0.001770533, -0.001037406),
    7: (0.0, -0.06076427, 0.0235294, -0.006563807, -0.03193347, 0.05132521, -0.04194668, 0.02057534, -0.005772655, 0.0007301274),
    8: (-1.812132, -0.06241899, -0.03973994, 0.09667109, -0.09044853, 0.04708864, -0.01445247, 0.002422641, -0.0001721026, 9.073365e-07),
    9: (-2.860738, -0.04734165, -0.04709438, 0.07683168, -0.05839284, 0.02702895, -0.008026437, 0.00148975, -0.0001559341, 6.968699e-06),
    10: (0.0, 0.02942258, -0.0361752, 0.0117982, -0.0006808059, -0.0008474622, 0.000316502, -5.044964e-05, 3.897629e-06, -1.192882e-07),
    11: (-6.552389, -0.00841641, 0.01142143, -0.01443069, 0.007550987, -0.002017744, 0.0003084693, -2.756824e-05, 1.350228e-06, -2.815563e-08),
    12: (3.127362, -0.0423935, -0.002484668, 0.004487098, -0.0009977661, 0.0001089466, -6.627126e-06, 2.159164e-07, -2.951845e-09, 0.0),
    13: (-7.455339, -0.04499311, 0.01216991, -0.002536888, 0.0003855505, -4.218955e-05, 3.183207e-06, -1.552975e-07, 4.396502e-09, -5.477229e-11),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.4832, None),  # 1
    (2.0717, 0.7389, 1.544),
    (6.2681, 0.1037, None),
    (7.0403, 0.287, 1.671),
    (4.1876, 0.4526, None),  # 5
    (17.8482, 0.4135, 1.535),
    (19.9806, 0.4196, None),
    (4.7024, 0.3557, 1.639),
    (4.2495, 0.4473, None),
    (-86.7437, 0.8696, 1.535),  # 10
    (-1.8961, 0.4928, None),
    (-9.9298, 0.5004, 1.535),
    (1.9415, 0.3845, None),
    (0.0, 0.21, 1.517),
    (0.0, 0.8236, None),  # 15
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
