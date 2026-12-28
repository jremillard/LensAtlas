"""US9019631B2/embodiment-8: miniature camera lens, 2 elements, 3.66 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 3.66 / 2.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.212, None),  # 1: stop
    (1.033, 0.619, (1.632, 63.8)),
    (2.458, 0.695, None),
    (-2.335, 1.485, (1.65, 21.4)),
    (19.508, 0.3, None),  # 5
    (0.0, 0.3, (1.517, 64.2)),
    (0.0, 0.354, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-0.51544, 3.1103e-02, 3.2948e-01, -1.4653e+00, 3.4686e+00, -2.9986e+00, 0.0),
    3: (-1.0, 5.3334e-02, -1.9822e-01, 9.3872e-01, -2.0621e+00, 7.943e-01, 0.0),
    4: (4.425, -3.8492e-01, 9.3054e-01, -1.0576e+01, 3.6352e+01, -5.6645e+01, 0.0),
    5: (11.645, -8.8844e-02, 6.9306e-02, -7.7677e-02, 4.2837e-02, -1.3447e-02, 1.8681e-03),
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
