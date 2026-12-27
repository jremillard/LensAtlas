"""US8432622B2/embodiment-9: wide-angle lens, 4 elements, 1.78 mm, f/2.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 1.78 / 2.2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (11.9603, 0.717, (1.535, 56.3)),  # 1
    (2.49569, 2.07, None),
    (0.0, 0.145, None),  # 3: stop
    (-9.8785, 1.555, (1.535, 56.3)),
    (-0.66927, 0.316, None),  # 5
    (-1.02967, 0.4, (1.607, 26.6)),
    (1.07399, 0.118, None),
    (1.29018, 1.777, (1.535, 56.3)),
    (-1.33379, 1.0, None),
    (0.0, 0.5, (1.517, 64.2)),  # 10
    (0.0, 0.602, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (3.0, 9.76518e-03, -4.30502e-04, 2.52885e-06, 3.01439e-07),
    2: (-0.00531971, 1.25356e-02, 1.25394e-03, 2.24508e-04, -2.68964e-04),
    4: (-14.241, -1.35093e-01, 3.80655e-02, -7.0767e-01, 7.28094e-01),
    5: (-2.31528, -1.09211e-01, -9.74569e-03, 9.38469e-04, -1.58212e-02),
    6: (-5.50718, -4.49345e-02, 6.15831e-03, 3.66338e-03, 2.55534e-04),
    7: (-15.2287, -1.48106e-02, 4.87647e-03, -1.12594e-03, -8.44516e-05),
    8: (-20.0, 1.25664e-02, -1.63343e-03, 3.86538e-04, 0.0),
    9: (-1.05412, 2.45512e-02, -4.18749e-03, 1.93976e-03, 2.26974e-07),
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
