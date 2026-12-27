"""US8441744B2/embodiment-4: miniature camera lens, 4 elements, 4.33 mm, f/2.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 4.33 / 2.5

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (3.8404, 0.419, (1.544, 55.9)),  # 1
    (-6.3054, -0.085, None),
    (0.0, 0.228, None),  # 3: stop
    (81.9672, 0.573, (1.544, 55.9)),
    (-4.8063, 0.574, None),  # 5
    (-0.6693, 0.483, (1.634, 23.8)),
    (-1.2761, 0.406, None),
    (2.16034, 1.35, (1.543, 56.5)),
    (11.7092, 1.0, None),
    (0.0, 0.4, (1.516, 64.1)),  # 10
    (0.0, 0.84, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-1.0, -8.36401e-02, -1.65856e-02, -5.80485e-02, -2.19445e-02, 1.97261e-02, 0.0, 0.0),
    2: (20.8532, -1.32167e-02, -7.59235e-02, -4.02171e-02, 3.55208e-02, 0.0, 0.0, 0.0),
    4: (-1.0, 1.13295e-01, -3.28605e-02, -8.47061e-02, 9.98757e-02, -2.84446e-02, 0.0, 0.0),
    5: (-38.2173, -1.47887e-02, -1.55913e-02, -6.82241e-02, 1.98242e-02, -7.95527e-03, 1.29402e-02, 0.0),
    6: (-1.95347, -1.87789e-01, 1.28567e-01, -9.73907e-04, -3.20033e-02, 1.28878e-02, 0.0, 0.0),
    7: (-1.01089, 4.69178e-02, 2.02097e-02, 1.79616e-02, 1.40435e-03, -2.7962e-03, -1.58698e-04, -1.21534e-08),
    8: (-8.32395, -6.7684e-03, 2.54808e-03, -6.335e-04, 1.05767e-04, -1.01653e-05, 5.098e-07, -1.38059e-08),
    9: (-1.0, -1.47002e-02, 2.1797e-03, -2.54821e-04, 1.23322e-05, -5.98197e-07, 1.70449e-07, 0.0),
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
