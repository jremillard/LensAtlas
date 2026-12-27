"""US8736986B2/embodiment-3: miniature camera lens, 2 elements, 2.66 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 2.66 / 2.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.073, None),  # 1: stop
    (1.344, 1.04, (1.544, 55.9)),
    (-10.862, 0.514, None),
    (28.71, 0.933, (1.64, 23.3)),
    (2.032, 0.2, None),  # 5
    (0.0, 0.4, (1.517, 64.2)),
    (0.0, 0.229, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-5.214, -5.1365e-02, -1.6723e-01, -2.9197e-01, 4.9325e-01, -5.372e-01, 0.0),
    2: (-2.1866, -2.1322e-01, 3.4377e+00, -2.0173e+01, 5.1391e+01, -4.4781e+01, 2.1878e-03),
    3: (-30.0, -3.2361e-01, 6.9639e-01, -2.5046e+00, 2.9469e+00, -1.5102e+00, 0.0),
    4: (30.0, -5.7823e-01, -8.7973e-01, 8.934e+00, -4.4576e+01, 9.7113e+01, -8.8882e+01),
    5: (-5.9694, -2.3683e-01, 2.1074e-01, -2.1459e-01, 1.3497e-01, -5.2349e-02, 9.2034e-03),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4}  # number: front surface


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
