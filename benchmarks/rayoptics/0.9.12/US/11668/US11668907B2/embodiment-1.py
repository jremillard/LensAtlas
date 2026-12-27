"""US11668907B2/embodiment-1: miniature camera lens, 6 elements, 7.22 mm, f/2.48. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 7.22 / 2.48

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.755, None),  # 1: stop
    (1.673, 1.14, (1.545, 56.1)),
    (13.629, 0.058, None),
    (5.151, 0.262, (1.669, 19.4)),
    (2.73, 0.789, None),  # 5
    (23.564, 0.287, (1.534, 55.9)),
    (9.974, 0.087, None),
    (0.0, 0.252, None),
    (-3.186, 0.245, (1.544, 56)),
    (-43.29, 1.25, None),  # 10
    (-3.315, 0.544, (1.669, 19.4)),
    (-1.97, 0.03, None),
    (-1.921, 0.392, (1.544, 56)),
    (-3.797, 0.3, None),
    (0.0, 0.11, (1.517, 64.2)),  # 15
    (0.0, 0.342, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.37918, 3.8702e-03, 5.8291e-04, -8.2964e-03, 1.8783e-02, -1.522e-02, 5.5569e-03, -7.7762e-04, 0.0, 0.0),
    3: (50.296, -3.978e-01, 1.0939e+00, -1.4968e+00, 1.1657e+00, -5.2827e-01, 1.3053e-01, -1.3706e-02, 0.0, 0.0),
    4: (3.184, -3.8483e-01, 1.2227e+00, -1.591e+00, 9.7074e-01, -1.9392e-01, -5.407e-02, 2.1766e-02, 0.0, 0.0),
    5: (0.46756, -1.7687e-02, 3.8515e-01, -3.1352e-01, -3.0164e-01, 5.9897e-01, -2.4256e-01, 0.0, 0.0, 0.0),
    6: (90.0, 1.7399e-01, -1.6117e-01, 2.7085e-01, -1.0074e+00, 1.788e+00, -1.1915e+00, 0.0, 0.0, 0.0),
    7: (72.752, 7.3739e-02, -1.5407e-01, -5.6511e-01, 8.2256e-01, -4.9741e-01, 0.0, 0.0, 0.0, 0.0),
    9: (-6.3993, -2.4224e-01, 3.755e-01, -5.249e+00, 2.4824e+01, -7.0154e+01, 1.1384e+02, -9.4508e+01, 3.0002e+01, 0.0),
    10: (90.0, -3.1918e-02, -2.0951e-01, 1.3413e+00, -6.0931e+00, 1.8408e+01, -3.3163e+01, 3.5236e+01, -2.0356e+01, 4.8759e+00),
    11: (0.44171, -1.8991e-02, 1.4344e-01, -2.412e-01, 2.1659e-01, -1.0826e-01, 2.504e-02, 1.096e-03, -1.7459e-03, 2.5076e-04),
    12: (-0.023209, 4.8245e-02, -6.793e-02, 1.0068e-01, -7.8175e-02, 3.3738e-02, -7.3966e-03, 6.4498e-04, 0.0, 0.0),
    13: (-0.0023425, 1.3779e-01, -3.697e-01, 5.5968e-01, -4.354e-01, 1.8996e-01, -4.3728e-02, 3.6328e-03, 3.4717e-04, -6.2357e-05),
    14: (0.22657, 1.5925e-02, -1.461e-01, 2.4392e-01, -2.0749e-01, 1.1013e-01, -3.8866e-02, 8.9504e-03, -1.2124e-03, 7.2469e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 9, 5: 11, 6: 13}  # number: front surface


def build(table, epd, first=1):
    """Surfaces of the lens from number `first` on."""
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = 1e10
    for number, (radius, thickness, glass) in enumerate(table, start=first):
        sm.add_surface([radius, thickness, *(glass or ())])
        if number == STOP:
            sm.set_stop()
        if number in ASPHERES:
            conic, *terms = ASPHERES[number]
            sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, *terms],  # starts with r^2
            )
    opm.update_model()
    return opm


def first_order(opm):
    return opm["analysis_results"]["parax_data"].fod


lens = build(ROWS, EPD)
out = {"f": first_order(lens).efl}
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = first_order(build(pair, 0.1, first=front)).efl
print(json.dumps(out))
