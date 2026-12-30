"""Wide-angle lens, 6 elements, 1.29 mm, f/1.95. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.064  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (1.731, 0.00029285, -4.6413e-06, 4.1476e-08, -2.656e-10, 1.1923e-12, -3.1823e-15, 3.7403e-18),
    2: (0.0, 0.0016807, -2.0018e-05, 6.662e-07, -3.5077e-08, 9.7208e-10, -1.1509e-11, 4.6881e-14),
    3: (-1.1758, -0.0026497, 7.5749e-05, -4.8558e-06, 1.3938e-07, -1.514e-09, 4.3365e-12, 0.0),
    4: (-1.0614, 0.034409, -0.0087411, 0.007435, -0.0022383, 0.00024917, -9.5094e-06, 1.3863e-06),
    5: (-1.7378, 0.0086953, 0.00047306, 0.00032502, -0.00034025, 0.00011851, -2.132e-06, 0.0),
    6: (89.669, 0.010501, -0.0019005, 0.00071382, -0.0013376, 0.00064675, -0.00013316, 1.075e-05),
    8: (-9.9047, 0.0083382, -0.026028, -0.06261, 0.055608, -0.07775, -0.09252, 0.0),
    9: (-4.0309, -0.1646, 0.1069, -0.38089, 0.44356, -0.21308, 0.013745, 0.0),
    10: (-5.8298, -0.23808, 0.33198, -0.68382, 0.82596, -0.46851, 0.11052, 0.0),
    11: (0.0, -0.085351, 0.13759, -0.13571, 0.094179, -0.034543, 0.0054304, 0.0),
    12: (-10.065, 0.010547, -0.0042868, 0.0017229, -0.0006123, 0.00011848, -8.8439e-06, 0.0),
    13: (-0.4503, 0.044005, -0.0081635, 0.0025424, -0.00069416, 6.2075e-05, -2.1604e-06, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (30.571, 4.0, 1.515),  # 1
    (39.604, 3.023, None),
    (3.533, 2.5, 1.544),
    (0.762, 3.739, None),
    (4.786, 2.292, 1.639),  # 5
    (-19.583, 1.164, None),
    (0.0, 0.006, None),
    (3.755, 0.996, 1.534),
    (-1.479, 0.081, None),
    (-1.486, 0.438, 1.65),  # 10
    (0.0, 0.401, None),
    (2.23, 2.357, 1.515),
    (-2.245, 0.4, None),
    (0.0, 0.21, 1.517),
    (0.0, 0.554, None),  # 15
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
