"""US8314999B1/embodiment-8: miniature camera lens, 4 elements, 3.15 mm, f/2.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 3.15 / 2.5

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.094, None),  # 1: stop
    (1.50685, 0.546, (1.544, 55.9)),
    (-6.2433, 0.283, None),
    (-1.26977, 0.403, (1.632, 23.4)),
    (-2.27177, 0.423, None),  # 5
    (2.27956, 0.383, (1.53, 55.8)),
    (1.37654, 0.222, None),
    (0.92552, 0.484, (1.53, 55.8)),
    (1.0157, 0.5, None),
    (0.0, 0.3, (1.516, 64.1)),  # 10
    (0.0, 0.317, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-6.74097, 1.63486e-01, -2.63529e-01, -1.5821e-02, -6.60114e-01, -2.66765e-03, 0.0),
    3: (-3.44368, -2.38109e-01, -2.25746e-01, -1.01533e-01, 1.5562e-01, -4.6703e-02, 0.0),
    4: (1.23193, -5.86586e-02, 6.01551e-01, -4.68451e-01, 1.02049e+00, 3.60005e-02, 0.0),
    5: (3.2973, 2.21127e-02, 3.24375e-01, 4.49278e-02, -1.43599e-04, 5.60826e-02, 0.0),
    6: (-0.680626, -1.52583e-01, 2.74188e-02, -1.14433e-02, 1.31846e-04, -7.59174e-03, -1.09404e-03),
    7: (-12.879, -4.30888e-02, -5.92926e-03, 4.68481e-03, -8.33727e-03, 2.73149e-03, -3.8367e-04),
    8: (-1.24159, -6.48643e-01, 5.6262e-01, -3.54887e-01, 1.21486e-01, -1.96761e-02, 1.20104e-03),
    9: (-2.29578, -3.39293e-01, 2.4556e-01, -1.20469e-01, 3.02042e-02, -3.82089e-03, 2.24082e-04),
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
