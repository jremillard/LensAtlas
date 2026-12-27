"""US8422146B1/embodiment-1: miniature camera lens, 4 elements, 2.18 mm, f/2.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 2.18 / 2.6

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.042, None),  # 1: stop
    (1.24564, 0.407, (1.544, 55.9)),
    (-12.6583, 0.246, None),
    (-2.84421, 0.23, (1.64, 23.3)),
    (10.1734, 0.18, None),  # 5
    (-2.26251, 0.547, (1.544, 55.9)),
    (-0.46824, 0.098, None),
    (-30.6554, 0.308, (1.544, 55.9)),
    (0.57489, 0.5, None),
    (0.0, 0.15, (1.517, 64.2)),  # 10
    (0.0, 0.256, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.565228, -3.9615e-02, -7.70707e-01, 3.82589e+00, -1.45816e+01, -2.51407e+00, -2.54034e-02, 0.0),
    3: (-30.0, -3.44468e-01, -1.19127e+00, 1.81393e+00, -5.46872e+00, -3.46778e-01, -8.48793e+00, 0.0),
    4: (8.57049, -5.12884e-01, -2.07815e+00, 1.51369e+00, 9.14414e+00, -1.35906e+00, 0.0, 0.0),
    5: (-1.0, -1.59713e-02, -6.81873e-01, -1.25876e+00, 6.29789e+00, -3.80351e+00, 0.0, 0.0),
    6: (1.45947, 1.64028e-01, 3.98271e-01, 1.7511e+00, -1.35527e+01, 2.70578e+01, -1.52233e+01, -3.68859e+00),
    7: (-3.11643, -5.98585e-01, 1.20339e+00, -9.5175e-01, 9.56768e-01, 1.52342e+00, -1.41962e+00, -9.44347e-01),
    8: (-1.0, -1.6678e-01, -4.41683e-02, 2.88529e-01, -1.62456e-01, -2.50769e-03, 2.37794e-02, -4.88725e-03),
    9: (-6.68253, -3.21495e-01, 3.32552e-01, -3.22557e-01, 2.20614e-01, -9.35965e-02, 2.07664e-02, -1.60634e-03),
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
