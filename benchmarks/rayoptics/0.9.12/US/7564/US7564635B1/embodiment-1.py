"""US7564635B1/embodiment-1: miniature camera lens, 3 elements, 2.62 mm, f/2.83. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 2.62 / 2.83

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.097, None),  # 1: stop
    (1.15742, 0.324, (1.544, 55.9)),
    (3.4287, 0.845, None),
    (-0.54216, 0.3, (1.544, 55.9)),
    (-0.63719, 0.05, None),  # 5
    (1.3683, 0.625, (1.544, 55.9)),
    (1.45676, 0.25, None),
    (0.0, 0.3, (1.517, 64.2)),
    (0.0, 0.05, None),
    (0.0, 0.4, (1.517, 64.2)),  # 10
    (0.0, 0.407, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-0.181882, 8.60233e-02, -1.50472e-02, 4.7595e-01, 0.0, 0.0),
    3: (36.0023, 5.25618e-03, -5.02195e-01, 2.79215e+00, -7.90842e+00, 0.0),
    4: (-0.610384, 4.00551e-01, 4.7588e-01, -4.4356e+00, 8.16882e+00, -8.56322e+00),
    5: (-0.924869, -6.63351e-02, 2.30581e-01, 5.25284e-01, 5.46476e-01, -8.42492e-01),
    6: (-7.88241, -1.03925e-01, 9.66128e-02, -4.34932e-02, 1.44641e-03, 1.80807e-03),
    7: (-6.45929, -1.87211e-01, 1.10788e-01, -4.33451e-02, 6.10503e-03, -3.48397e-04),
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
