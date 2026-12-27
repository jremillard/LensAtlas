"""US9316809B2/embodiment-7: miniature camera lens, 4 elements, 2.73 mm, f/2.45. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 2.73 / 2.45

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.189, 0.373, (1.544, 55.9)),  # 1
    (14.565, 0.002, None),
    (0.0, 0.295, None),  # 3: stop
    (-1.304, 0.301, (1.634, 23.8)),
    (-1.99, 0.476, None),  # 5
    (-1.332, 0.261, (1.544, 55.9)),
    (-3.859, 0.11, None),
    (0.839, 0.869, (1.544, 55.9)),
    (1.136, 0.5, None),
    (0.0, 0.3, (1.517, 64.2)),  # 10
    (0.0, 0.154, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-1.1432, 6.8974e-02, 4.8658e-02, -2.0737e-01, -3.7613e-01, -7.6563e-01, -2.4506e+00, -4.4067e+00),
    2: (-90.0, 3.295e-02, -2.1958e+00, 1.4443e+01, -5.2107e+01, 6.3495e+01, -1.0796e-01, 2.193e-02),
    4: (-5.9923, -1.0662e-01, -1.7749e-01, -6.8064e-01, -2.4641e+00, 2.1228e+01, -4.1081e+01, 1.5163e-01),
    5: (-30.026, 1.2026e-01, -4.124e-02, 2.9738e-01, -4.303e-02, -3.4453e-01, -6.663e-02, 8.982e-01),
    6: (-31.479, 3.575e-01, -5.8625e-01, 5.8878e-01, -4.2442e-01, 1.8468e-01, -3.8528e-02, -3.1857e-03),
    7: (-1.0, 7.0281e-03, -1.5258e-02, 3.0846e-02, -1.902e-02, 2.0591e-03, -1.2067e-03, 6.3612e-04),
    8: (-6.4689, -3.9319e-02, -1.2935e-01, 1.3429e-01, -5.9597e-02, 1.4956e-02, -2.1202e-03, 1.3415e-04),
    9: (-3.9816, -4.7913e-02, -1.4618e-02, 1.9491e-02, -8.8148e-03, 2.2571e-03, -3.5511e-04, 2.6712e-05),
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
