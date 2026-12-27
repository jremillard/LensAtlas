"""US12111450B2/example-3: miniature camera lens, 7 elements, 1.5 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.5 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (3.1114, 0.16, (1.546, 56.09)),  # 1
    (0.8314, 0.595, None),
    (2.0476, 0.4248, (1.677, 19.24)),
    (12959.0528, 0.1, None),
    (-2.4647, 0.4348, (1.537, 55.71)),  # 5
    (2.7232, 0.1, None),
    (0.0, 0.0155, None),  # 7: stop
    (2.5016, 0.9563, (1.546, 56.09)),
    (-0.9455, 0.1, None),
    (-0.6967, 0.16, (1.677, 19.24)),  # 10
    (-1.4001, 0.402, None),
    (3.3981, 1.1489, (1.537, 55.71)),
    (-2.0917, 1.4789, None),
    (2.6621, 0.3032, (1.537, 55.71)),
    (5.6443, 0.4034, None),  # 15
    (0.0, 0.21, (1.518, 64.17)),
    (0.0, 0.24, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A30
    1: (0.0, -2.6401e-02, -5.6701e-03, 2.1183e-03, -2.4938e-04, 1.3966e-05, -3.3916e-07, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    2: (-1.0, 1.7277e-01, 5.4028e-02, 1.9715e-02, 8.9807e-03, 4.5094e-03, 2.4025e-03, 1.3436e-03, 7.563e-04, 4.3188e-04, 2.4333e-04, 1.3614e-04, 7.1704e-05, 3.5672e-05, 1.1823e-05),
    3: (0.0, -1.1818e-02, 7.0694e-03, -2.8839e-03, 2.3722e-03, -6.0169e-04, -9.1762e-05, 1.1055e-04, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (0.0, -3.0801e-03, -1.3022e-03, -2.4398e-04, 5.4533e-04, -2.521e-04, 2.0799e-05, 1.1174e-05, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (0.0, 5.2214e-02, -5.0236e-03, 6.3679e-04, -4.0014e-04, -3.5943e-05, 1.9224e-04, -5.4931e-05, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    6: (0.0, 2.2613e-02, 4.2404e-04, -3.8586e-04, -3.4678e-04, 1.2441e-05, 5.875e-05, 2.9897e-05, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    8: (0.0, 2.2473e-02, 3.1429e-03, 6.7702e-05, -1.1291e-03, 2.7366e-04, 3.2019e-04, -2.9148e-04, 4.0675e-05, 1.2897e-04, -9.7627e-05, -3.7269e-05, 4.0786e-05, 0.0, 0.0),
    9: (0.0, -1.2158e-01, -5.1556e-02, -2.9893e-02, -2.2311e-02, -1.7242e-02, -1.2388e-02, -9.2349e-03, -6.709e-03, -4.8665e-03, -3.2961e-03, -1.633e-03, 0.0, 0.0, 0.0),
    10: (-1.0, -1.5088e-02, -3.0028e-02, -1.8294e-03, -7.9975e-05, -3.4219e-04, 1.7051e-04, -1.2734e-04, -2.0006e-05, 2.5046e-05, 4.5683e-06, 1.425e-06, 9.5334e-07, 0.0, 0.0),
    11: (0.0, 2.2644e-01, -3.385e-02, 6.5749e-03, -7.3784e-04, -2.3282e-04, 2.4961e-04, -1.7144e-04, 1.1552e-04, -5.9795e-05, -2.7617e-06, 1.4287e-05, 2.2036e-07, -5.5568e-07, -1.7705e-06),
    12: (0.0, -1.5047e-01, 2.712e-02, -3.7704e-03, 1.5554e-03, -6.3648e-04, 2.7761e-04, -1.2355e-04, 6.0199e-05, -1.2529e-05, 2.2725e-06, -4.3426e-06, 0.0, 0.0, 0.0),
    13: (0.0, -3.315e-02, 3.1531e-02, 1.8328e-03, 1.1493e-03, 4.2408e-05, -2.5681e-05, 2.3585e-05, -2.396e-05, 7.2531e-07, -3.0714e-06, 3.6861e-06, -2.6297e-07, 0.0, 0.0),
    14: (0.0, -1.2198e+00, 1.4785e-01, 2.3756e-02, -3.6323e-02, 1.8074e-02, -3.4956e-03, -9.8476e-04, 8.8626e-04, -5.1881e-04, 7.5988e-05, -3.2417e-05, -2.5661e-05, -5.3085e-05, 0.0),
    15: (0.0, -7.5775e-01, -1.2115e-01, 1.2068e-01, -5.6141e-02, 2.639e-02, -8.2236e-03, 1.65e-03, -1.095e-03, -4.8943e-04, 4.614e-04, -2.4812e-04, 2.2445e-04, 0.0, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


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
