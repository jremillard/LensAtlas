"""US11487089B2/embodiment-5: miniature camera lens, 5 elements, 3.04 mm, f/2.25. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
OBJECT_DISTANCE = 400.0
STOP = 1
EPD = 3.04 / 2.25

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.233, None),  # 1: stop
    (1.033, 0.39, (1.545, 56.1)),
    (3.369, 0.068, None),
    (100.0, 0.18, (1.669, 19.5)),
    (5.761, 0.102, None),  # 5
    (0.0, 0.099, None),
    (41.424, 0.212, (1.669, 19.5)),
    (11.93, 0.129, None),
    (0.0, 0.273, None),
    (-17.06, 0.33, (1.566, 37.4)),  # 10
    (-2.293, 0.286, None),
    (2.32, 0.436, (1.544, 56)),
    (1.006, 0.35, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.426, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (0.0, -4.7614e-02, 4.4401e-01, -2.6969e+00, 7.3597e+00, -1.0776e+01, 4.5511e+00, 0.0, 0.0, 0.0),
    3: (0.0, -2.9034e-01, 3.4979e-01, -1.051e+00, 5.2993e+00, -1.0793e+01, 5.4081e+00, 0.0, 0.0, 0.0),
    4: (0.0, -3.2187e-01, 1.945e+00, -4.9909e+00, 1.4794e+01, -2.3354e+01, 1.3503e+01, 0.0, 0.0, 0.0),
    5: (0.0, -6.1645e-02, 4.1319e-02, 1.1957e+01, -6.294e+01, 1.5533e+02, -1.4862e+02, 0.0, 0.0, 0.0),
    7: (0.0, -4.8179e-01, -2.876e+00, 3.917e+01, -3.0149e+02, 1.4542e+03, -4.259e+03, 6.9045e+03, -4.7587e+03, 0.0),
    8: (0.0, -3.5773e-01, -9.7849e-01, 8.1152e+00, -3.3335e+01, 8.5109e+01, -1.2942e+02, 1.1147e+02, -4.5848e+01, 5.0001e+00),
    10: (0.0, 2.4148e-01, -1.0819e+00, 2.9794e+00, -6.0105e+00, 8.3455e+00, -7.753e+00, 4.4435e+00, -1.3832e+00, 1.7675e-01),
    11: (-1.0, 1.428e-01, -4.841e-01, 1.1076e+00, -1.1134e+00, 4.3573e-01, 6.2756e-02, -1.1597e-01, 3.7838e-02, -4.169e-03),
    12: (0.0, -6.4541e-01, 1.055e-01, 5.1678e-01, -5.4523e-01, 2.7153e-01, -7.8738e-02, 1.3601e-02, -1.301e-03, 5.3103e-05),
    13: (-1.0, -7.1599e-01, 6.7686e-01, -5.1406e-01, 2.8755e-01, -1.1263e-01, 2.945e-02, -4.8541e-03, 4.5486e-04, -1.8462e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 7, 4: 10, 5: 12}  # number: front surface


def build(table, epd, distance=1e10, first=1):
    """Surfaces of the lens from number `first` on."""
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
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


lens = build(ROWS, EPD, distance=OBJECT_DISTANCE)
out = {"f": first_order(lens).efl}
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = first_order(build(pair, 0.1, first=front)).efl
print(json.dumps(out))
