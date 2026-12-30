"""Projection lens with an image inside, 22 elements, 8.16 mm, f/1.89. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 33
EPD = 0.41  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16, A17, A18, A19, A20
    1: (-0.58999095, 0.0010024299, -1.5024146e-05, -1.9167614e-06, 1.0203374e-07, -4.2568831e-10, -8.4148099e-11, 1.5475494e-12, 3.1519899e-14, -1.0719992e-15, -3.2832655e-18, 3.6711736e-19, -1.3712002e-21, -6.9189687e-23, 5.2031897e-25, 6.88436e-27, -6.9413262e-29, -2.8342047e-31, 3.4280103e-33),
    2: (0.4999954, 0.0012605711, -5.3045762e-05, 9.589639e-07, -4.4276228e-08, 2.8806096e-09, -1.3460921e-11, -3.1847352e-12, 3.4902474e-14, 2.115293e-15, -3.0362462e-17, -7.4949034e-19, 1.0889694e-20, 2.0437725e-22, -3.3116307e-24, -1.0544676e-26, 1.3689396e-28, 3.1777434e-30, -2.5212082e-32),
    23: (-2.0295965, -6.0237058e-06, 1.2980808e-05, -1.1048679e-06, 9.0087625e-08, -1.7688263e-09, -2.6678792e-10, 1.2121146e-11, 2.5522414e-13, -2.1571165e-14, -1.2498451e-17, 1.923357e-17, -1.6956894e-19, -9.1019012e-21, 1.5112413e-22, 2.1314245e-24, -5.9102745e-26, -1.9015014e-28, 9.2181084e-30),
    24: (-1.23403084, -7.5963198e-05, 3.5041616e-05, -3.7737154e-06, 2.8065918e-07, -3.6723686e-09, -9.3326498e-10, 5.4743621e-11, 2.2639224e-13, -1.201217e-13, 3.0623695e-15, 9.3072831e-17, -5.5557182e-18, 1.8553936e-20, 3.7494435e-21, -6.467935e-23, -6.7845507e-25, 2.5450917e-26, -1.6529642e-28),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-49.352, 6.2009, 1.53158),  # 1
    (-589.3033, 15.9991, None),
    (147.1289, 2.599, 1.80518),
    (38.0779, 16.5008, None),
    (216.0961, 1.65, 1.59282),  # 5
    (28.4646, 21.5487, None),
    (-34.77, 1.4508, 1.497),
    (-598.8344, 1.7823, None),
    (-145.0858, 10.9998, 1.7725),
    (-40.275, 8.2014, None),  # 10
    (-34.178, 1.7801, 1.59282),
    (-109.9796, 1.044, None),
    (-330.1369, 14.5008, 1.62299),
    (-45.3179, 12.386, None),
    (121.3891, 4.9991, 1.92286),  # 15
    (704.1801, 66.0941, None),
    (65.2561, 15.0069, 1.48749),
    (-82.8908, 4.5535, None),
    (-261.2348, 10.509, 1.6516),
    (-37.9935, 1.4991, 1.80518),  # 20
    (34.727, 22.5091, 1.497),
    (-50.6759, 12.9627, None),
    (-52.0756, 6.7991, 1.58313),
    (-39.5285, 25.8325, None),
    (112.7138, 11.9991, 1.80518),  # 25
    (-441.133, 129.5346, None),
    (-1232.2797, 2.15, 1.72047),
    (59.9312, 20.8191, 1.5168),
    (-85.4862, 0.9991, None),
    (65.1706, 13.0012, 1.618),  # 30
    (-229.6473, 27.2802, None),
    (38.0523, 4.6305, 1.71736),
    (24.5564, 26.5675, None),
    (-21.0534, 0.9491, 1.738),
    (695.5711, 0.4991, None),  # 35
    (-509.1829, 8.4996, 1.59282),
    (-30.6166, 0.1993, None),
    (824.6118, 10.7991, 1.497),
    (-34.9526, 25.0879, None),
    (200.0595, 6.7991, 1.92286),  # 40
    (-154.1413, 21.269, None),
    (0.0, 42.694, 1.51633),
    (0.0, 5.417577, None),  # 43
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
# The patent leaves out the minus sign.
out["f"] = abs(focal_length(lens))
print(json.dumps(out))
