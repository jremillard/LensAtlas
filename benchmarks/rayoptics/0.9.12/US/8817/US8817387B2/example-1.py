"""US8817387B2/example-1: wide-angle lens, 4 elements, 2 mm, f/2.15. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 2 / 2.15

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (32.33, 0.8, (1.593, 68.6)),  # 1
    (2.15, 1.5, None),
    (-5.42, 2.0, (1.531, 56)),
    (-2.38, 0.3, None),
    (0.0, 0.05, None),  # 5: stop
    (3.97, 1.5, (1.531, 56)),
    (-1.62, 0.2, None),
    (9.13, 0.5, (1.621, 24)),
    (1.8, 1.0, None),
    (0.0, 0.35, (1.516, 64.1)),  # 10
    (0.0, 1.08, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, -4.469e-02, -1.383e-03, 8.312e-04, 6.779e-04),
    4: (-5.0, -4.687e-02, 1.569e-02, 0.0, 0.0),
    6: (0.0, -2.545e-02, 3.733e-03, 4.286e-03, -1.096e-02),
    7: (-0.85, 2.893e-02, -1.226e-02, -5.113e-03, 2.004e-04),
    8: (-0.5, -1.136e-02, -1.067e-02, -6.037e-03, 0.0),
    9: (-1.0, -2.118e-02, -1.123e-03, -1.726e-03, 0.0),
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
