"""US9798105B2/embodiment-6: wide-angle lens, 4 elements, 1.05 mm, f/2.75. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.05 / 2.75

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (8.217, 2.071, (1.544, 55.9)),  # 1
    (0.642, 0.5, None),
    (2.974, 0.905, (1.645, 22.5)),
    (2.56, 0.05, None),
    (0.0, -0.011, None),  # 5: stop
    (1.003, 0.951, (1.544, 55.9)),
    (-0.652, 0.07, None),
    (2.347, 0.311, (1.632, 23.4)),
    (0.969, 0.2, None),
    (0.0, 0.2, (1.517, 64.2)),  # 10
    (0.0, 0.05, None),
    (0.0, 0.4, (1.517, 64.2)),
    (0.0, 0.563, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-1.0, -2.7258e-03, 1.4644e-04, 0.0, 0.0),
    2: (-1.0442, -4.7566e-03, 2.4162e-02, 1.0853e-01, 0.0),
    3: (-55.266, 0.0, 0.0, 0.0, 0.0),
    4: (34.353, 0.0, 0.0, 0.0, 0.0),
    6: (-9.8792, 8.9356e-01, -2.677e+00, 7.2119e+00, -7.0487e+00),
    7: (-0.55052, -5.2808e-01, 3.1453e+00, -8.6639e+00, 1.0678e+01),
    8: (-1.0, -1.8879e+00, 3.0078e+00, -5.5274e+00, -1.8428e+00),
    9: (-1.0, -1.4565e+00, 2.1929e+00, -2.6938e+00, 1.4169e+00),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8}  # number: front surface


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
