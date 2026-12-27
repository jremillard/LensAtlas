"""US8649112B2/embodiment-3: miniature camera lens, 5 elements, 4.58 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 4.58 / 2.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.41134, 0.684, (1.603, 60.6)),  # 1
    (11.5899, 0.048, None),
    (0.0, 0.05, None),  # 3: stop
    (4.3894, 0.306, (1.64, 23.3)),
    (1.85789, 0.529, None),  # 5
    (-4.2115, 0.36, (1.64, 23.3)),
    (-5.2636, 0.12, None),
    (-1.17522, 0.28, (1.544, 55.9)),
    (-1.42458, 0.05, None),
    (15.0241, 1.4, (1.535, 56.3)),  # 10
    (-93.633, 0.6, None),
    (0.0, 0.3, (1.517, 64.2)),
    (0.0, 0.466, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-6.25828, 2.63734e-01, -2.59359e-01, 2.9346e-01, -2.61429e-01, 1.2683e-01, -2.07054e-02),
    2: (-10.0, -4.1355e-02, 4.10118e-02, -5.06806e-02, 8.81505e-02, 4.9927e-02, -1.28206e-01),
    4: (-0.325286, -2.2562e-02, 1.12745e-01, 5.89988e-02, -1.51751e-01, 3.94072e-01, -2.56665e-01),
    5: (-1.0, 5.82522e-02, 1.15136e-01, 3.55626e-02, 3.96682e-02, 2.94559e-01, 1.12872e-01),
    6: (-3.46083, -1.77495e-01, -2.67854e-01, 3.02728e-01, -2.71307e-01, -3.92566e-01, 0.0),
    7: (-11.7939, -1.11976e-01, -6.22061e-02, 7.5951e-02, -7.19154e-02, 3.74298e-02, 0.0),
    8: (-0.296772, 2.36848e-01, 9.7264e-02, -2.40008e-01, 2.89649e-01, -1.6625e-01, 3.73959e-02),
    9: (-6.08398, -4.08674e-02, 1.54135e-01, -1.19623e-01, 6.08073e-02, -2.03556e-02, 2.93456e-03),
    10: (-1.0, -3.46434e-02, -1.00395e-02, 9.30729e-03, -9.9121e-04, -2.05353e-04, 1.434e-05),
    11: (-1.0, -3.94984e-02, 1.09812e-02, -5.84422e-03, 1.38137e-03, -1.75441e-04, 9.59097e-06),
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
