"""US10031317B2/embodiment-7: miniature camera lens, 3 elements, 3.72 mm, f/2.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 3.72 / 2.7

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.242, None),  # 1: stop
    (1.074, 0.46, (1.535, 55.7)),
    (-8.134, 0.08, None),
    (-26.845, 1.0, (1.65, 21.5)),
    (1.598, 0.396, None),  # 5
    (-1.731, 1.0, (1.535, 55.7)),
    (-2.801, 0.2, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.381, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-0.85313, 5.4283e-02, 2.2277e-01, -9.2927e-01, 1.8545e+00, -1.3577e+00, 0.0),
    3: (90.0, 3.4274e-03, 4.7082e-02, -6.4559e-01, 2.3698e+00, -2.3609e+00, 0.0),
    4: (68.053, -5.7314e-02, 2.6602e-02, -3.3582e-01, 1.8343e+00, -2.1992e+00, 0.0),
    5: (-90.0, 2.2856e+00, -2.0815e+01, 1.4298e+02, -5.8251e+02, 1.2667e+03, -1.0836e+03),
    6: (1.9949, -3.8531e-01, -1.8537e+00, 6.081e+00, -2.2524e+00, -9.5794e+01, 2.0605e+02),
    7: (2.7724, -1.5014e-01, -2.1834e-01, 5.9345e-01, -8.1872e-01, 5.4634e-01, -1.4227e-01),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6}  # number: front surface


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
