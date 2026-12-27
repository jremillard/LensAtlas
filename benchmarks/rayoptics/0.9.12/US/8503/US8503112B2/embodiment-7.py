"""US8503112B2/embodiment-7: miniature camera lens, 4 elements, 4.24 mm, f/2.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 4.24 / 2.3

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.04, None),  # 1: stop
    (3.715, 0.615, (1.514, 56.8)),
    (-52.4184, 0.808, None),
    (33.8966, 0.336, (1.634, 23.8)),
    (4.0176, 0.151, None),  # 5
    (-28.4007, 2.6, (1.535, 56.3)),
    (-1.2492, 0.07, None),
    (1.95797, 0.69, (1.614, 25.6)),
    (0.88224, 1.3, None),
    (0.0, 0.7, (1.517, 64.2)),  # 10
    (0.0, 0.281, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-2.33888, -4.60108e-03, -1.56613e-03, -6.11729e-03, -9.6287e-04, -5.4389e-04, 0.0, 0.0),
    3: (-43.0, -2.31755e-02, -2.05733e-02, 1.23818e-02, -1.10719e-02, 3.6676e-04, 0.0, 0.0),
    4: (43.0, -1.31508e-01, 3.72994e-02, -3.86777e-02, 1.16254e-02, -3.48922e-03, 0.0, 0.0),
    5: (-11.4217, -6.3507e-02, 1.63695e-02, -5.15893e-03, 5.78069e-04, 4.07447e-05, 0.0, 0.0),
    6: (43.0, 2.87536e-02, -4.2455e-02, 3.23839e-02, -1.51634e-02, 4.24837e-03, -6.42867e-04, 4.0568e-05),
    7: (-2.71895, -3.06902e-02, 1.65467e-03, 1.20222e-05, -1.02275e-04, 1.7778e-05, 1.78212e-07, 0.0),
    8: (-6.06407, -1.41152e-02, -1.7243e-03, 6.3071e-04, -2.21722e-05, -1.1403e-05, 1.46607e-06, -5.33576e-08),
    9: (-3.00705, -2.04083e-02, 1.7211e-03, 2.2272e-04, -9.80496e-05, 1.37185e-05, -9.48673e-07, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8}  # number: front surface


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
