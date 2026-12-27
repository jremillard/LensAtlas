"""US8405919B2/embodiment-6: miniature camera lens, 4 elements, 2.98 mm, f/2.86. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 2.98 / 2.86

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.9143, 0.357, (1.514, 56.8)),  # 1
    (9.4396, 0.075, None),
    (0.0, 0.354, None),  # 3: stop
    (2.13252, 0.252, (1.544, 55.9)),
    (2.11886, 0.601, None),  # 5
    (15.3846, 0.769, (1.535, 56.3)),
    (-0.64574, 0.122, None),
    (-2.39782, 0.243, (1.544, 55.9)),
    (0.74513, 0.7, None),
    (0.0, 0.3, (1.516, 64.1)),  # 10
    (0.0, 0.088, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-2.21984, -3.53189e-02, -7.65708e-02, -2.02192e-02, -7.83938e-02, 2.77381e-02, 0.0),
    2: (-21.0306, -1.41449e-01, -5.6654e-02, -9.7241e-02, 3.27348e-01, -3.25429e-01, 0.0),
    4: (4.64291, -2.82662e-01, -3.45769e-02, -1.89225e-01, 1.4236e-01, -6.46968e-03, 1.02628e-01),
    5: (3.5343, -1.97103e-01, -1.06744e-01, -1.05156e-02, 7.56033e-02, -1.39203e-01, 1.45291e-01),
    6: (-6.61041, -7.76928e-02, -1.51394e-02, 1.71739e-01, -2.07581e-01, 7.11239e-02, -2.81237e-03),
    7: (-4.20542, -2.14311e-01, 1.00177e-01, 8.17248e-02, -6.08849e-02, 1.9602e-02, -4.66134e-03),
    8: (-0.97794, -2.19714e-01, 1.22943e-01, -1.23235e-03, -2.73884e-03, 2.08879e-04, -7.99322e-04),
    9: (-8.60297, -1.47805e-01, 7.80997e-02, -3.1474e-02, 6.45014e-03, -3.3809e-04, -5.13843e-05),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8}  # number: front surface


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
