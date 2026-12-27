"""US9417434B1/embodiment-6: miniature camera lens, 6 elements, 4.37 mm, f/2.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 4.37 / 2.7

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.573, 0.51, (1.544, 55.9)),  # 1
    (4.961, 0.03, None),
    (5.127, 0.23, (1.639, 23.5)),
    (2.47, 0.127, None),
    (0.0, 0.041, None),  # 5: stop
    (1.941, 0.668, (1.544, 55.9)),
    (12.086, 0.539, None),
    (-2.115, 0.7, (1.608, 25.7)),
    (-1.834, 0.368, None),
    (-1.041, 0.561, (1.608, 25.7)),  # 10
    (-2.507, 0.05, None),
    (-4.817, 0.419, (1.544, 55.9)),
    (-3.439, 0.2, None),
    (0.0, 0.248, (1.517, 64.2)),
    (0.0, 0.13, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.14634, -3.161e-02, -3.905e-02, 3.1698e-02, -8.1256e-02, 6.9967e-02, -2.206e-02),
    2: (-1.0, -1.3135e-01, 1.4198e-01, -5.6833e-02, -1.4515e-01, 2.0165e-01, -8.0374e-02),
    3: (22.832, -1.6035e-01, 3.1479e-01, -2.855e-01, 1.5864e-03, 1.6306e-01, -9.4883e-02),
    4: (-16.308, -1.3683e-02, 2.2372e-01, -2.4481e-01, 1.9155e-01, -8.6685e-02, 9.3997e-02),
    6: (-1.0, -1.0388e-01, 1.7379e-01, -4.0726e-02, -8.769e-03, 1.604e-01, -3.9718e-02),
    7: (-36.307, -8.1309e-02, -5.3452e-02, 5.7565e-02, -7.5913e-03, -8.9785e-02, 2.3693e-01),
    8: (-1.0, -2.039e-01, -2.6803e-01, 2.1736e-01, -8.8536e-01, 5.712e-01, 1.2069e-01),
    9: (1.1629, 1.0969e-01, -1.488e-01, 1.2421e-01, -6.8616e-02, -2.0852e-02, 4.4717e-02),
    10: (-3.6484, -7.1177e-02, -5.2949e-02, 2.1935e-02, -7.8718e-04, -8.2123e-02, 5.5724e-02),
    11: (-6.8036, -1.4754e-01, 7.5384e-02, -1.2064e-03, -2.9452e-02, 1.5257e-02, -2.5558e-03),
    12: (5.2999, -4.3844e-02, 4.4463e-02, -9.2652e-03, -3.9089e-04, 1.9819e-04, -5.9321e-06),
    13: (-90.0, 8.2335e-02, -6.6513e-02, 2.0938e-02, -1.7204e-03, -4.8085e-04, 7.925e-05),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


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
