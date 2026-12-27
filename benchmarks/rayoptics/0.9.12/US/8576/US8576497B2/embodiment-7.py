"""US8576497B2/embodiment-7: miniature camera lens, 5 elements, 4.98 mm, f/2.48. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 4.98 / 2.48

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (4.3014, 0.6, (1.544, 55.9)),  # 1
    (1.77779, 1.953, None),
    (-17.3582, 3.0, (1.544, 55.9)),
    (-4.8202, -0.325, None),
    (0.0, 0.385, None),  # 5: stop
    (5.6452, 2.994, (1.62, 60.3)),
    (-5.6452, 0.05, None),
    (7.5758, 0.382, (1.634, 23.8)),
    (2.42889, 0.171, None),
    (23.1699, 0.568, (1.544, 55.9)),  # 10
    (-9.5214, 3.0, None),
    (0.0, 0.3, (1.516, 64.1)),
    (0.0, 2.657, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-0.343187, 5.32151e-03, -1.41075e-03, 3.79184e-05, 1.14685e-06, 0.0, 0.0),
    2: (-0.834183, 2.42342e-02, 4.98972e-04, 1.17381e-04, -5.83761e-05, 0.0, 0.0),
    3: (0.0, 2.47348e-03, -3.01495e-04, 1.55425e-04, -1.76914e-05, 0.0, 0.0),
    4: (0.335932, -1.49478e-04, 6.70273e-05, -5.92443e-05, 1.02585e-05, 0.0, 0.0),
    8: (-97.747, -3.5872e-02, 8.60092e-03, -9.4095e-04, 6.95737e-05, -5.15384e-06, -4.17365e-07),
    9: (-7.72907, -9.55858e-03, 1.51397e-03, 9.03342e-04, -1.54501e-04, 0.0, 0.0),
    10: (-1.0, 2.32855e-02, 2.50135e-03, -4.1363e-04, -3.63263e-05, 0.0, 0.0),
    11: (-99.0, 1.15687e-02, 1.04276e-02, -2.02032e-03, 8.03968e-05, 0.0, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10}  # number: front surface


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
