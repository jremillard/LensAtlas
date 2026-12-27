"""US8649114B2/embodiment-1: miniature camera lens, 3 elements, 3.53 mm, f/2.78. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 3.53 / 2.78

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.099, None),  # 1: stop
    (1.293, 0.733, (1.544, 55.9)),
    (4.341, 0.208, None),
    (2.138, 0.3, (1.64, 23.3)),
    (1.726, 0.418, None),  # 5
    (-100.0, 1.485, (1.544, 55.9)),
    (6.311, 0.3, None),
    (0.0, 0.2, (1.517, 64.2)),
    (0.0, 0.356, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-0.46086, -1.5999e-02, 6.2053e-02, -2.7803e-01, 5.2379e-01, -5.7888e-01, -5.6824e-01),
    3: (-17.17, -1.7437e-01, -3.7469e-02, -5.2299e-01, -8.9667e-02, 5.3004e-01, -3.7201e-01),
    4: (-19.62, -7.9162e-02, -8.7437e-03, -1.0876e+00, 7.6353e-01, -2.8875e-01, -2.0166e+00),
    5: (-11.187, 1.0484e-01, 6.7745e-02, -2.6934e-01, 1.7933e-01, 1.3032e-01, -1.2127e-01),
    6: (-1.0, -1.824e-01, 6.9256e-02, 3.502e-03, 7.4167e-03, 3.3846e-03, 6.5577e-04),
    7: (1.5877, -6.7029e-02, 9.1321e-03, -3.8509e-03, 5.9023e-04, 6.5978e-05, -3.7101e-05),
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
