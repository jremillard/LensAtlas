"""US9279960B2/embodiment-8: miniature camera lens, 6 elements, 4.17 mm, f/2.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 4.17 / 2.3

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.267, None),  # 1: stop
    (1.712, 0.496, (1.544, 55.9)),
    (-246.053, 0.068, None),
    (2.903, 0.204, (1.65, 21.4)),
    (1.616, 0.699, None),  # 5
    (5.944, 0.24, (1.65, 21.4)),
    (4.512, 0.192, None),
    (-24.923, 0.709, (1.544, 55.9)),
    (61.157, 0.05, None),
    (8.388, 0.653, (1.544, 55.9)),  # 10
    (-75.485, 0.05, None),
    (1.549, 0.8, (1.544, 55.9)),
    (1.35, 0.6, None),
    (0.0, 0.3, (1.517, 64.2)),
    (0.0, 0.292, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (1.2503, -2.1281e-02, -1.0878e-02, -1.1853e-02, 3.4426e-03, 6.2896e-04, -8.3279e-03, 0.0),
    3: (-1.0, 4.1822e-02, -1.2965e-02, 1.1195e-02, 7.0524e-03, -3.0961e-02, 2.1335e-02, 0.0),
    4: (-1.0, -6.8932e-02, 7.8671e-02, -5.2568e-03, -1.3399e-01, 1.5318e-01, -5.9873e-02, 0.0),
    5: (-5.0251, 3.1371e-02, 5.048e-02, -2.6538e-02, 7.0257e-03, -1.0637e-02, 1.6153e-02, 0.0),
    6: (3.0, -8.2476e-02, -8.4993e-02, 2.0326e-01, -2.6185e-01, 1.686e-01, -3.6456e-02, -2.7439e-03),
    7: (0.36041, -8.3135e-02, -8.2339e-02, 1.9641e-01, -2.179e-01, 1.3022e-01, -3.4861e-02, 2.8853e-03),
    8: (3.0, -7.1427e-02, 5.9617e-02, -1.8152e-02, 3.5383e-03, -4.0028e-04, -4.6094e-06, 0.0),
    9: (3.0, -1.4172e-01, 9.9061e-02, -8.2257e-02, 5.592e-02, -2.0092e-02, 3.4864e-03, -2.3463e-04),
    10: (-20.0, 1.0431e-01, -1.2143e-01, 6.2994e-02, -2.3861e-02, 5.3731e-03, -4.9317e-04, 0.0),
    11: (3.0, 1.207e-01, -7.3599e-02, 1.7777e-02, -2.2038e-03, 1.2897e-04, -5.637e-06, 3.6916e-07),
    12: (-2.8971, -1.0092e-01, 7.103e-04, 1.2384e-02, -3.8178e-03, 5.1838e-04, -3.3852e-05, 8.5773e-07),
    13: (-1.0146, -1.715e-01, 5.8674e-02, -1.8256e-02, 4.0365e-03, -5.2936e-04, 3.6512e-05, -1.0219e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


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
