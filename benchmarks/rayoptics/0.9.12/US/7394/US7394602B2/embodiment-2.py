"""US7394602B2/embodiment-2: miniature camera lens, 3 elements, 2.89 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 2.89 / 2.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.01836, 0.602, (1.543, 60.3)),  # 1
    (3.824, 0.053, None),
    (0.0, 0.528, None),  # 3: stop
    (-0.62407, 0.35, (1.632, 23.4)),
    (-0.89356, 0.07, None),  # 5
    (2.02762, 0.697, (1.53, 55.8)),
    (2.59896, 0.15, None),
    (0.0, 0.3, (1.517, 64.1)),
    (0.0, 0.05, None),
    (0.0, 0.55, (1.517, 64.1)),  # 10
    (0.0, 0.301, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-0.448235, 3.6567e-02, 9.28051e-02, -1.73164e-01, 0.0, 0.0),
    2: (-33.1506, 5.121e-02, -6.00915e-01, 1.02124e+00, 0.0, 0.0),
    4: (-1.12702, -1.36123e-01, -2.91997e+00, 1.79892e+01, -6.29711e+01, 6.53559e+01),
    5: (-0.181125, -8.93404e-02, 5.88791e-01, 1.64984e-01, 0.0, 0.0),
    6: (-29.0359, -1.24396e-01, 1.34962e-01, -7.5636e-02, 2.09185e-02, -2.34988e-03),
    7: (-6.90682, -1.68098e-01, 6.08137e-02, -2.3583e-02, 6.08246e-03, -1.07127e-03),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6}  # number: front surface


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
