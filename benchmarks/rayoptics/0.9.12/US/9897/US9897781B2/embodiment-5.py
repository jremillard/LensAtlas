"""US9897781B2/embodiment-5: miniature camera lens, 7 elements, 2.658 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 2.658 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (78.44093391, 2.059, (1.497, 81.61)),  # 1
    (9.864218248, 5.534, None),
    (82.95493693, 2.025, (1.565, 58)),
    (4.473865046, 4.767, None),
    (13.06873949, 18.316, (1.514, 56.8)),  # 5
    (-8.749115477, 0.02, None),
    (0.0, 0.261, None),  # 7: stop
    (5.444472206, 3.686, (1.565, 58)),
    (-8.593935657, 0.431, None),
    (-11.87053122, 0.704, (1.65, 21.4)),  # 10
    (3.924147368, 0.458, None),
    (6.367907046, 2.067, (1.565, 58)),
    (39.95876781, 1.772, None),
    (23.66118522, 1.527, (1.565, 58)),
    (-9.312791095, 1.0, None),  # 15
    (0.0, 0.3, (1.517, 64.2)),
    (0.0, 0.066, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (28.10825, -6.799335e-06, -6.731892e-07, -3.530358e-09, -2.716428e-11, 1.264335e-12, -6.306011e-15),
    4: (-0.5867691, -5.327326e-04, 9.39822e-07, 7.394151e-08, -3.111966e-09, -1.766775e-10, 6.39384e-16),
    5: (-2.194192, -1.071668e-04, 1.829093e-06, 4.138303e-08, 2.891616e-10, -6.993999e-11, -1.074549e-15),
    6: (-5.332142, -5.621117e-04, 4.686561e-05, -2.648136e-06, 8.654276e-08, 2.030168e-11, -2.623768e-19),
    8: (-1.820742, 1.366355e-03, 3.475834e-05, -6.462562e-07, 6.372447e-08, 1.276437e-17, 1.198977e-18),
    9: (-31.26614, -1.591155e-03, 1.192688e-04, -3.186547e-06, -9.841871e-08, 8.001695e-12, -3.759464e-18),
    10: (-1.940813, -1.408259e-03, 2.786411e-05, 5.222525e-06, -5.617882e-07, -9.150074e-17, 4.276341e-18),
    11: (-6.973946, 2.264427e-03, -2.294631e-05, 1.294146e-05, 1.341617e-07, -1.878201e-16, 3.844848e-18),
    12: (-12.96745, 2.488044e-03, 3.023923e-04, -9.071695e-06, -1.312266e-07, -1.990954e-17, 4.233951e-18),
    13: (50.0, 2.149299e-03, 2.393012e-04, 4.483743e-05, -3.008351e-06, 1.458525e-16, 4.892837e-18),
    14: (-8.912197, -3.242087e-03, -1.413817e-04, -2.427665e-06, 5.119703e-07, -2.375686e-12, -5.182299e-18),
    15: (-50.0, -2.54125e-03, -1.032062e-04, -5.536322e-06, 4.096858e-07, 4.556038e-12, -4.985547e-19),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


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
