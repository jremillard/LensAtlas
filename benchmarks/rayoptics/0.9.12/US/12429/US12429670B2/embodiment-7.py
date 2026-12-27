"""US12429670B2/embodiment-7: wide-angle lens, 5 elements, 1.04 mm, f/1.41. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 1.04 / 1.41

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-1.7697, 0.35, (1.536, 56.1)),  # 1
    (13.7475, 0.832, None),
    (0.0, 0.071, None),  # 3: stop
    (-4.5699, 0.65, (1.616, 23.5)),
    (-6.0435, 0.065, None),  # 5
    (0.0, 0.05, None),
    (1.6031, 0.529, (1.616, 23.5)),
    (-2.0726, 0.162, None),
    (-0.6701, 0.75, (1.535, 56)),
    (-1.0221, 0.05, None),  # 10
    (1.615, 1.094, (1.634, 20.4)),
    (5.1626, 0.482, None),
    (0.0, 0.21, (1.508, 64.2)),
    (0.0, 0.319, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A24
    1: (-25.192, 3.066784e-01, -3.3953107e-01, 2.8223631e-01, -1.6211147e-01, 6.1920139e-02, -1.5188156e-02, 2.2253696e-03, -1.633499e-04, 3.4805985e-06, 0.0, 0.0),
    2: (0.0, 8.2347509e-01, -1.138532e+00, 1.0846953e+00, -1.371329e-01, -8.1648813e-01, 6.7599098e-01, -1.6068397e-01, 0.0, 0.0, 0.0, 0.0),
    4: (0.0, -3.0173849e-02, -5.4826696e+00, 8.7039741e+01, -7.9597946e+02, 4.2652308e+03, -1.3079779e+04, 2.0895469e+04, -1.3188568e+04, 0.0, 0.0, 0.0),
    5: (0.0, -7.9877285e-01, 9.658789e-01, -2.3252717e-01, -2.8828457e+00, 1.2790807e+01, -2.4766471e+01, 2.1373514e+01, -6.6889808e+00, 0.0, 0.0, 0.0),
    7: (0.0, -6.7397257e-01, 1.5099633e+00, -8.0465214e+00, 2.4377046e+01, -4.0083799e+01, 3.8758918e+01, -2.2241652e+01, 7.0361224e+00, -9.4657766e-01, 0.0, 0.0),
    8: (-40.4127, -1.0919197e-01, 3.4003288e+00, -1.3600945e+01, 2.6953231e+01, -3.201513e+01, 2.3758394e+01, -1.0822447e+01, 2.814883e+00, -3.485247e-01, 1.0981898e-02, 0.0),
    9: (-1.0, 1.2390351e+00, 7.9503335e-01, -6.0744547e+00, 1.0448122e+01, -8.843775e+00, 3.1164777e+00, 7.2240893e-01, -1.0899832e+00, 3.8038421e-01, -4.7045559e-02, 0.0),
    10: (-1.0, 5.1110998e-01, -1.0282144e+00, 1.7500556e+00, -2.4745948e+00, 2.8315828e+00, -2.2042219e+00, 1.025264e+00, -2.5176009e-01, 2.3866063e-02, 3.9053282e-04, 0.0),
    11: (0.0, 1.737035e-01, -9.457273e-01, 2.0222481e+00, -2.8717991e+00, 2.5965067e+00, -1.3103736e+00, 1.4236676e-01, 2.4157568e-01, -1.5265006e-01, 3.8518524e-02, -3.7125085e-03),
    12: (-1.0, -1.216112e-01, 4.2097922e-01, -9.5696271e-01, 1.4407174e+00, -1.540773e+00, 1.1926031e+00, -6.5733234e-01, 2.4798296e-01, -6.027597e-02, 8.46263e-03, -5.2011406e-04),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 7, 4: 9, 5: 11}  # number: front surface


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
