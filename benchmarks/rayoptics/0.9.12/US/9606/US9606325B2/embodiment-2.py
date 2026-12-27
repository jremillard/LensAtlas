"""US9606325B2/embodiment-2: miniature camera lens, 5 elements, 5.34 mm, f/2.84. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 5.34 / 2.84

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.309, None),  # 1: stop
    (1.548, 0.782, (1.544, 55.9)),
    (-7.235, 0.05, None),
    (4.883, 0.288, (1.639, 23.5)),
    (1.54, 0.35, None),  # 5
    (-17.191, 0.308, (1.544, 55.9)),
    (19.157, 1.047, None),
    (-7.762, 0.613, (1.639, 23.5)),
    (-3.979, 0.334, None),
    (4.635, 0.431, (1.544, 55.9)),  # 10
    (2.079, 0.5, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.423, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-0.29526, 9.7831e-03, 5.7445e-03, -1.3484e-02, 1.7604e-02, -9.2424e-03, 0.0),
    3: (18.323, 8.5819e-02, -1.5628e-01, 2.2825e-01, -1.7077e-01, 4.4838e-02, 1.5747e-11),
    4: (-46.318, 3.5994e-02, -1.5755e-01, 3.1031e-01, -2.3522e-01, 5.1043e-02, 0.0),
    5: (-2.3537, 1.3368e-02, 1.0683e-01, -1.1949e-01, 4.7544e-01, -3.5228e-01, 0.0),
    6: (28.553, 8.4792e-02, -1.3036e-02, 2.8226e-02, 2.0677e-01, -1.8547e-01, 0.0),
    7: (-48.53, 8.8998e-02, 3.3244e-03, -1.0081e-02, 1.2613e-01, -1.0102e-01, 0.0),
    8: (28.542, 3.4628e-03, -3.9941e-02, 1.2994e-02, 5.2787e-04, 7.0911e-04, 0.0),
    9: (-3.092, 5.8638e-04, -4.7916e-02, 2.9263e-02, -9.7021e-03, 1.5582e-03, 0.0),
    10: (-4.8664, -1.4743e-01, 2.787e-02, 1.4952e-02, -8.3897e-03, 1.1565e-03, 0.0),
    11: (-0.48746, -1.9573e-01, 7.815e-02, -2.4302e-02, 5.3117e-03, -8.1708e-04, 6.0177e-05),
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
