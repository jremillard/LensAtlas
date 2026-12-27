"""US8693108B2/embodiment-9: miniature camera lens, 5 elements, 3.08 mm, f/2.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 3.08 / 2.7

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.491, 0.383, (1.544, 55.9)),  # 1
    (-164.627, 0.011, None),
    (0.0, 0.265, None),  # 3: stop
    (-1.346, 0.23, (1.64, 23.3)),
    (-3.655, 0.126, None),  # 5
    (2.409, 0.385, (1.544, 55.9)),
    (-8.681, 0.442, None),
    (-0.97, 0.484, (1.544, 55.9)),
    (-0.638, 0.11, None),
    (2.897, 0.355, (1.535, 56.3)),  # 10
    (0.705, 0.5, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.481, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-1.5005, 1.2701e-02, 6.9309e-02, -1.0526e+00, 2.7912e+00, -4.6359e+00, 1.3257e+00),
    2: (-1.0, -1.0674e-01, -1.7677e-01, -7.6101e-02, -1.2303e+00, 2.1962e+00, -1.1185e+00),
    4: (-3.8983, 1.0297e-01, -2.1242e-01, -2.5461e-01, 2.1974e-01, 7.3129e-01, -7.7133e-01),
    5: (-50.857, -3.1239e-02, 4.6736e-01, -9.6441e-01, -1.7127e-01, 1.801e+00, -1.2314e+00),
    6: (-16.413, -2.1799e-01, 4.6252e-01, -1.8645e+00, 4.3707e+00, -7.118e+00, 4.2392e+00),
    7: (0.83826, -1.1984e-01, -4.0818e-01, 1.2268e+00, -1.8234e+00, 9.4352e-01, 7.8441e-02),
    8: (-0.9801, 4.9582e-03, -3.9789e-01, 5.1557e-01, 9.5317e-01, -1.4796e+00, 5.2413e-01),
    9: (-3.248, -3.6657e-01, 5.5985e-01, -9.6124e-01, 1.3933e+00, -9.0287e-01, 2.0595e-01),
    10: (-83.516, -1.3016e-01, -3.3906e-02, 9.2476e-02, -8.5276e-02, 3.1006e-02, -3.5616e-03),
    11: (-6.3913, -1.7438e-01, 1.2674e-01, -8.3401e-02, 3.2474e-02, -7.1783e-03, 6.7411e-04),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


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
