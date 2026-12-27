"""US10139594B2/embodiment-8: camera lens, 4 elements, 11.82 mm, f/3.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 11.82 / 3.1

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.516, None),  # 1: stop
    (2.966, 1.657, (1.544, 55.9)),
    (-13.527, 0.07, None),
    (-7.284, 2.041, (1.607, 26.6)),
    (12.515, 0.546, None),  # 5
    (-11.154, 0.582, (1.65, 21.5)),
    (-6.915, 0.092, None),
    (-3.947, 0.43, (1.544, 55.9)),
    (-17.119, 0.701, None),
    (0.0, 0.3, (1.517, 64.2)),  # 10
    (0.0, 4.635, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.045909, -5.254e-03, 2.2548e-03, -3.0153e-03, 1.4936e-03, -4.676e-04, 6.9137e-05, -4.2447e-06),
    3: (18.465, -3.208e-02, 5.9174e-02, -4.8433e-02, 1.8234e-02, -3.3423e-03, 2.4235e-04, 0.0),
    4: (5.3121, -1.2353e-02, 5.567e-02, -4.5805e-02, 1.7713e-02, -3.3269e-03, 2.5157e-04, 0.0),
    5: (78.918, 1.3319e-02, 1.659e-02, -1.8974e-02, 1.2876e-02, -3.2128e-03, 0.0, 0.0),
    6: (45.63, -2.4918e-02, 6.571e-03, -7.2176e-03, -4.0606e-03, 8.2959e-03, -3.2118e-03, 0.0),
    7: (4.5453, -4.4562e-03, -1.8978e-02, -5.0662e-03, 1.7525e-02, -8.3175e-03, 1.1444e-03, 0.0),
    8: (1.4327, 3.1751e-02, -5.559e-02, 4.033e-02, -1.1778e-02, 1.754e-03, -1.3682e-04, 4.7803e-06),
    9: (31.698, 5.3115e-03, -1.8032e-02, 1.844e-02, -1.0918e-02, 3.5372e-03, -5.3443e-04, 2.9669e-05),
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
