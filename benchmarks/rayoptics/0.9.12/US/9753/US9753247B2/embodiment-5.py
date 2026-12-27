"""US9753247B2/embodiment-5: miniature camera lens, 4 elements, 4.1 mm, f/3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 4.1 / 3

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (5.869, 0.444, (1.544, 55.9)),  # 1
    (-3.501, -0.075, None),
    (0.0, 1.204, None),  # 3: stop
    (-0.557, 0.35, (1.65, 21.4)),
    (-1.072, 0.07, None),  # 5
    (1.265, 0.65, (1.544, 55.9)),
    (82.305, 0.045, None),
    (-14.166, 0.84, (1.535, 55.7)),
    (47.315, 1.5, None),
    (0.0, 0.4, (1.517, 64.2)),  # 10
    (0.0, 0.554, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-9.791, -9.8805e-02, -8.6203e-02, 1.428e-02, -9.9834e-02, 0.0, 0.0),
    2: (-1.6932, -1.3655e-01, -2.3827e-02, -7.1151e-02, 4.6064e-02, 0.0, 0.0),
    4: (-2.5036, -2.2675e-01, 2.4726e-01, 1.8792e-01, -1.8617e-01, 1.2522e-02, 6.4333e-04),
    5: (-1.8391, -2.3509e-02, 6.3181e-02, 5.7894e-02, -4.8654e-02, 3.2286e-02, -1.295e-02),
    6: (-10.0, -2.1729e-03, -5.8126e-03, 3.1999e-03, -3.8278e-04, -8.6113e-07, 0.0),
    7: (-10.0, 1.6564e-02, 7.3902e-03, -4.7069e-03, 1.0101e-03, -8.4047e-05, 0.0),
    8: (-1.0, 6.0681e-02, -5.8663e-03, -1.3567e-03, 4.6576e-04, -3.9192e-05, 0.0),
    9: (-10.0, 1.2623e-02, -4.9859e-03, 8.0669e-04, 1.9513e-04, -3.3644e-05, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8}  # number: front surface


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
