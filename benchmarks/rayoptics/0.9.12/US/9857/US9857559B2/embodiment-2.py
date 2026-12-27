"""US9857559B2/embodiment-2: miniature camera lens, 6 elements, 6.07 mm, f/2.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 6.07 / 2.4

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.469, None),  # 1: stop
    (1.856, 0.694, (1.544, 55.9)),
    (11.18, 0.077, None),
    (18.112, 0.23, (1.64, 23.3)),
    (3.398, 0.368, None),  # 5
    (4.073, 0.592, (1.544, 55.9)),
    (11.198, 0.901, None),
    (-2.54, 0.338, (1.64, 23.3)),
    (-2.503, 0.03, None),
    (2.595, 0.435, (1.544, 55.9)),  # 10
    (2.136, 0.706, None),
    (-3.863, 0.431, (1.544, 55.9)),
    (-21.734, 0.475, None),
    (0.0, 0.285, (1.517, 64.2)),
    (0.0, 0.609, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (0.17378, -2.2843e-03, -5.4466e-03, 1.6515e-02, -2.5082e-02, 1.6995e-02, -5.0445e-03),
    3: (-1.0, -5.1227e-02, 6.7566e-02, -1.8551e-02, -4.5702e-02, 4.1245e-02, -1.073e-02),
    4: (50.0, -1.175e-01, 1.8145e-01, -1.1029e-01, -3.2424e-04, 3.4657e-02, -1.0908e-02),
    5: (-17.548, -4.9402e-02, 1.119e-01, -6.9735e-02, 2.0478e-02, 7.3267e-03, -1.4475e-04),
    6: (-1.0073, -8.0771e-02, -2.1948e-03, -3.9664e-03, 1.5094e-02, -1.2059e-02, 5.786e-03),
    7: (-3.5173, -4.3747e-02, -2.8477e-02, 1.0613e-02, 1.4782e-03, -2.8401e-03, 1.1588e-03),
    8: (-1.2659, 1.5739e-01, -2.2709e-01, 1.6973e-01, -1.0303e-01, 2.962e-02, -2.0459e-03),
    9: (0.18214, 8.3586e-02, -8.8761e-02, 4.8741e-02, -2.4788e-02, 6.0066e-03, -5.2468e-05),
    10: (-12.613, -1.4953e-01, 4.0819e-02, -1.6126e-02, 5.1557e-03, -8e-04, -4.9155e-04),
    11: (-9.4963, -5.319e-02, 6.1885e-03, 1.1721e-02, -5.6278e-03, 9.269e-04, -3.6645e-05),
    12: (-8.5912, -3.4194e-02, 1.0457e-02, -7.3614e-04, 8.7954e-05, 1.561e-05, -2.3279e-06),
    13: (-12.603, -3.7245e-02, 5.8712e-03, -1.3906e-03, 5.6291e-05, -1.9796e-06, -1.096e-07),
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
