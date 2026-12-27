"""US9277152B2/embodiment-6: miniature camera lens, 6 elements, 2.98 mm, f/2.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 2.98 / 2.3

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (3.251, 0.281, (1.535, 55.7)),  # 1
    (3.587, 0.05, None),
    (0.0, 0.05, None),  # 3: stop
    (1.92, 0.458, (1.544, 55.9)),
    (-47.366, 0.127, None),  # 5
    (14.0, 0.24, (1.64, 23.3)),
    (3.682, 0.335, None),
    (-3.962, 0.502, (1.544, 55.9)),
    (-1.784, 0.112, None),
    (1.81, 0.277, (1.53, 55.8)),  # 10
    (1.658, 0.483, None),
    (1.198, 0.378, (1.535, 55.7)),
    (0.866, 0.5, None),
    (0.0, 0.2, (1.517, 64.2)),
    (0.0, 0.208, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-24.754, -6.5366e-02, 8.7473e-02, -3.1709e-01, 4.3445e-01, -1.9446e-01, 0.0, 0.0),
    2: (-5.5784, -4.1686e-01, 7.2161e-01, -1.3907e+00, 2.1001e+00, -1.3224e+00, 0.0, 0.0),
    4: (1.7708, -3.7484e-01, 5.6231e-01, -1.4004e+00, 1.9458e+00, -5.07e-02, -1.7886e+00, 0.0),
    5: (-10.0, -2.7962e-01, -3.3071e-02, 2.3566e-01, -5.4182e-01, 1.7302e+00, -1.8688e+00, 0.0),
    6: (1.7982, -3.3752e-01, 1.4108e-02, 2.8236e-01, 1.8125e-02, 1.8507e-01, -5.6184e-01, 0.0),
    7: (-9.4973, -9.7791e-02, 3.2985e-02, 1.0225e-01, -1.3947e-01, 4.8908e-02, -2.2811e-02, 0.0),
    8: (-1.4101, 4.9693e-02, -7.2682e-02, 3.9459e-01, -7.174e-01, 6.0186e-01, -2.0609e-01, 0.0),
    9: (-8.8958, -2.3671e-01, 2.4951e-01, -1.7026e-01, 1.3116e-01, -3.7729e-02, -1.7371e-03, 0.0),
    10: (-3.431, 1.9715e-02, -1.9563e-01, 1.2981e-01, -4.4703e-02, 8.4443e-03, -1.865e-03, 0.0),
    11: (-2.2143, 8.8476e-02, -3.2422e-01, 3.0264e-01, -1.6991e-01, 5.9357e-02, -1.2046e-02, 1.0754e-03),
    12: (-2.519, -2.1773e-01, 3.3994e-02, 1.9692e-02, -1.0466e-02, 2.1763e-03, -2.1471e-04, 7.9916e-06),
    13: (-2.2267, -2.0201e-01, 1.0439e-01, -4.3839e-02, 1.2953e-02, -2.3863e-03, 2.4287e-04, -1.0356e-05),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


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
