"""US9435986B2/embodiment-4: miniature camera lens, 7 elements, 4.61 mm, f/2.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 4.61 / 2.3

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (2.38967, 0.633, (1.544, 55.9)),  # 1
    (48.8381, 0.047, None),
    (8.7124, 0.24, (1.64, 23.3)),
    (4.5373, 0.091, None),
    (0.0, 0.208, None),  # 5: stop
    (-12.4717, 0.237, (1.64, 23.3)),
    (-48.3175, 0.222, None),
    (6.1789, 0.462, (1.544, 55.9)),
    (-16.8467, 0.521, None),
    (-1.09758, 0.28, (1.65, 21.4)),  # 10
    (-1.52459, 0.035, None),
    (4.3557, 0.802, (1.544, 55.9)),
    (-2.70615, 0.504, None),
    (-4.0282, 0.703, (1.535, 56.3)),
    (2.55993, 0.5, None),  # 15
    (0.0, 0.3, (1.517, 64.2)),
    (0.0, 0.315, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (1.5761, -7.07207e-03, -1.73645e-02, 2.79532e-02, -3.14039e-02, 1.74531e-02, -4.70458e-03),
    2: (0.0, -2.87756e-02, 7.01684e-02, -4.79826e-02, -9.04108e-04, 1.24907e-02, -3.6663e-03),
    3: (22.4432, -9.04706e-02, 1.09158e-01, -7.54503e-02, 9.41003e-03, 1.80847e-02, -5.00907e-03),
    4: (-9.8161, -6.10678e-02, 3.92193e-02, -9.10816e-03, -1.62587e-02, 1.36062e-02, 1.38208e-03),
    6: (0.0, -4.44285e-02, -2.89024e-03, 3.4502e-03, -1.87971e-02, 0.0, 0.0),
    7: (0.0, -6.62324e-02, 2.37827e-02, -3.96313e-03, -1.35674e-02, -4.41316e-04, 3.73746e-04),
    8: (-29.615, -7.68638e-02, 1.57132e-04, 6.90401e-03, -1.61108e-03, -2.05109e-04, 1.46854e-04),
    9: (-20.0, -5.17014e-02, -3.08132e-02, 6.97349e-03, 1.31243e-03, 0.0, 0.0),
    10: (-2.26652, 1.10874e-01, -1.74659e-01, 9.48529e-02, -4.06977e-02, 1.37104e-02, -2.37068e-03),
    11: (-4.54917, 1.52213e-02, -5.08872e-02, 2.77209e-02, -1.11489e-02, 2.97559e-03, -2.24668e-04),
    12: (1.18222, -6.34381e-02, 2.49561e-02, -7.40096e-03, 5.43575e-04, -2.86123e-05, 1.63381e-05),
    13: (-4.28114, 7.42374e-03, -8.55673e-03, 8.95202e-03, -3.66943e-03, 5.9293e-04, -2.99776e-05),
    14: (-1.42975, -4.49002e-02, 7.09692e-03, -3.08539e-04, 1.94081e-05, 7.86735e-06, -6.29814e-07),
    15: (-11.4325, -2.28851e-02, 3.88514e-03, -6.48704e-04, 5.58332e-05, -1.82732e-06, -9.15485e-09),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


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
