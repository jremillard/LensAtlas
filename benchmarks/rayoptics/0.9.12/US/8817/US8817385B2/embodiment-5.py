"""US8817385B2/embodiment-5: miniature camera lens, 5 elements, 2.96 mm, f/2.25. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 2.96 / 2.25

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.064, None),  # 1: stop
    (1.442, 0.599, (1.544, 55.9)),
    (-11.627, 0.123, None),
    (-16.339, 0.25, (1.64, 23.3)),
    (3.494, 0.193, None),  # 5
    (-4.057, 0.535, (1.544, 55.9)),
    (-0.734, 0.15, None),
    (-0.564, 0.252, (1.64, 23.3)),
    (-0.7, 0.375, None),
    (-1.547, 0.272, (1.535, 56.3)),  # 10
    (3.011, 0.4, None),
    (0.0, 0.2, (1.517, 64.2)),
    (0.0, 0.298, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.046836, -2.7679e-02, 6.9995e-02, -6.4655e-01, 1.1805e+00, -7.5181e-01, -1.452e+00, 0.0),
    3: (-1.0, -2.4837e-01, 5.2886e-03, -4.9691e-01, -1.6125e-01, 1.3401e+00, -1.2624e+00, 0.0),
    4: (-1.0, -5.1891e-01, 4.1284e-01, -1.3364e+00, 1.498e+00, 4.296e-01, -5.4713e-01, 0.0),
    5: (-1.0, -3.3618e-01, 3.7315e-01, -6.6841e-01, 1.6637e-01, 1.093e+00, -9.6038e-01, 0.0),
    6: (-1.0, -1.7708e-01, 2.1283e-01, 2.0132e-01, -2.8528e-01, -1.2593e+00, 3.3463e+00, -2.3995e+00),
    7: (-0.48361, 7.1081e-01, -1.9612e-01, 1.2767e-01, 3.6527e-01, -3.0407e-01, 2.164e-01, -1.449e-02),
    8: (-2.1154, 7.7463e-01, -8.5627e-01, 7.6737e-01, -6.4295e-01, 2.1451e-01, 1.9305e-01, -1.9234e-01),
    9: (-2.2714, 3.8183e-01, -2.949e-01, 1.8264e-01, 4.7906e-02, -8.3066e-02, -4.46e-02, 3.5534e-02),
    10: (-14.787, -1.7619e-01, 1.0374e-01, -8.0881e-02, 4.8812e-02, 2.4041e-02, -3.1124e-02, 7.324e-03),
    11: (-2.6761, -1.692e-01, 8.645e-02, -4.5127e-02, 1.352e-02, -1.1631e-03, -5.0717e-04, 1.0284e-04),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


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
