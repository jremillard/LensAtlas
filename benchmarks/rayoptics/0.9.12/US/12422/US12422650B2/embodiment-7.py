"""US12422650B2/embodiment-7: miniature camera lens, 5 elements, 1.98 mm, f/2.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 1.98 / 2.2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-1.3468, 1.135, (1.545, 56.1)),  # 1
    (-1.6825, 0.05, None),
    (0.0, 0.01, None),  # 3: stop
    (0.0, 2.0, (1.945, 17.9)),
    (0.0, 0.1, None),  # 5
    (0.0, 0.03, None),
    (2.1565, 0.903, (1.544, 56)),
    (-1.769, -0.27, None),
    (0.0, 0.606, None),
    (-3.9065, 0.571, (1.686, 18.4)),  # 10
    (-9.1491, 0.2, None),
    (-0.7023, 0.468, (1.544, 56)),
    (-0.8369, 0.09, None),
    (11.0237, 0.3, (1.686, 18.4)),
    (-671.0002, 0.34, None),  # 15
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.301, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A30
    1: (-9.27984, -3.4161952e-01, 7.5260165e-01, -1.3416492e+00, 1.8472559e+00, -1.7761829e+00, 1.0766197e+00, -3.4752874e-01, 3.8219652e-02, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    2: (-13.9345, -2.4619081e-01, 4.252315e-01, 1.398659e+00, -1.5296014e+01, 6.2579994e+01, -1.4040571e+02, 1.6902061e+02, -8.5525244e+01, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    7: (0.970177, 5.0490128e-02, -1.9902537e-02, -1.3145575e-01, 6.2793528e-01, -1.4913474e+00, 2.0402429e+00, -1.6606976e+00, 7.5595239e-01, -1.5042692e-01, 0.0, 0.0, 0.0, 0.0, 0.0),
    8: (0.903576, 1.7887831e-01, -5.4224012e-01, 1.3676214e+00, -1.4517911e+00, 3.3537023e-01, 6.0593538e-01, -4.7847275e-01, 8.5970434e-02, 9.651666e-03, 0.0, 0.0, 0.0, 0.0, 0.0),
    10: (9.29053, 1.7409314e-01, -1.3422875e+00, -1.579586e+00, 2.0074297e+01, -5.1625292e+01, 6.8510397e+01, -5.2662413e+01, 2.3415449e+01, -5.596218e+00, 5.7968636e-01, 0.0, 0.0, 0.0, 0.0),
    11: (0.0, 6.4287264e-01, -2.5622642e+00, 7.46406e+00, -2.4020492e+01, 5.7989965e+01, -8.447352e+01, 7.0592246e+01, -3.1239318e+01, 5.6750418e+00, -1.5344462e-05, 0.0, 0.0, 0.0, 0.0),
    12: (-1.0, 1.1049946e+00, -6.3690302e+00, 7.5963943e+01, -4.8957832e+02, 2.0062112e+03, -5.7655683e+03, 1.2105808e+04, -1.8813046e+04, 2.1582503e+04, -1.8009484e+04, 1.0611874e+04, -4.1804115e+03, 9.872242e+02, -1.0562725e+02),
    13: (-1.0, -1.4939281e+00, 8.8814654e+00, -2.3239897e+01, 4.0054733e+01, -2.9899375e+01, -5.5495206e+01, 2.1751869e+02, -3.7178523e+02, 4.1859802e+02, -3.3574036e+02, 1.9108238e+02, -7.3271956e+01, 1.6938852e+01, -1.7817125e+00),
    14: (0.0, -1.6018034e+00, 7.0247091e+00, -1.9434666e+01, 3.6116407e+01, -4.6501473e+01, 4.0789948e+01, -2.2907582e+01, 7.3390708e+00, -1.0141262e+00, -6.1315917e-08, 0.0, 0.0, 0.0, 0.0),
    15: (0.0, 2.6910882e-02, -1.1904713e+00, 4.5205906e+00, -8.9898481e+00, 1.0728964e+01, -7.8486293e+00, 3.4508976e+00, -8.397723e-01, 8.7141764e-02, 0.0, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 7, 3: 10, 4: 12, 5: 14}  # number: front surface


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
