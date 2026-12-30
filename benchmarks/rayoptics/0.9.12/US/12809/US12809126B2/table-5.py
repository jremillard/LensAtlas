"""Camera lens, 6 elements, 11 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.55  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20, A22
    1: (0.046381908, 0.000143378, -0.00066529, 0.0, 0.000799753, -0.00058769, 0.000255937, -6.84e-05, 1.08e-05, -9.28e-07, 3.24e-08),
    2: (0.0, -0.00244845, 0.000214082, 0.0, -0.00013306, -1.65e-05, 1.74e-05, -3.41e-06, 1.9e-07, 0.0, 0.0),
    3: (0.0, -0.01273479, 0.001545415, 0.0, 8.2e-05, -0.00019381, 9.37e-05, -1.62e-05, 1.01e-06, 0.0, 0.0),
    4: (-0.98149433, -0.00892919, 0.001761674, 0.0, 9.76e-05, -0.00013644, 8.71e-05, -1.71e-05, 1.87e-06, 0.0, 0.0),
    5: (0.0, -0.0135381, -0.00537051, 0.0, 0.003560648, -0.00186887, 0.000634867, -9.78e-05, 5.7e-06, 0.0, 0.0),
    6: (0.0, -0.00872241, -0.0059172, 0.0, 0.004269246, -0.00212046, 0.000686197, -0.00010807, 6.77e-06, 0.0, 0.0),
    7: (0.0, 0.010629187, -0.00106217, 0.0, -0.00261445, 0.003237134, -0.00183686, 0.000587729, -0.00010881, 1.09e-05, -4.69e-07),
    8: (0.0, -0.08914484, 0.062891248, 0.0, -0.03704833, 0.016325642, -0.00503812, 0.00103419, -0.00013315, 9.65e-06, -2.99e-07),
    9: (-2.91888087, -0.11997467, 0.058240752, 0.0, -0.02405694, 0.008425136, -0.00222717, 0.000397471, -4.45e-05, 2.82e-06, -7.75e-08),
    10: (-6.29906879, -0.02691704, 0.017801583, 0.0, -0.00622822, 0.001822405, -0.00042723, 6.78e-05, -6.53e-06, 3.44e-07, -7.58e-09),
    11: (-11.3467528, 0.00988836, 0.004835096, 0.0, -0.00422249, 0.001305575, -0.00022878, 2.46e-05, -1.61e-06, 5.83e-08, -9.03e-10),
    12: (0.0, -0.02106639, 0.001512609, 0.0, 9.72e-05, -7.49e-05, 1.52e-05, -1.76e-06, 1.21e-07, -4.69e-09, 7.96e-11),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (3.115, 1.486, 1.5343),  # 1
    (18.97, 0.05, None),
    (5.482, 0.305, 1.6714),
    (3.349, 1.075, None),
    (17.723, 0.404, 1.5343),  # 5
    (14.114, 0.919, None),
    (-3.358, 0.443, 1.6714),
    (-17.782, 0.155, None),
    (4.357, 0.886, 1.567),
    (-1.568, 0.121, None),  # 10
    (-2.037, 0.514, 1.5343),
    (5.82, 0.444, None),
    (0.0, 0.21, 1.5231),
    (0.0, 4.487, None),  # 14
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
