"""US9753251B2/embodiment-2: miniature camera lens, 3 elements, 2.657 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
OBJECT_DISTANCE = 3000.0
STOP = 1
EPD = 2.657 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.09475, None),  # 1: stop
    (2.34707, 1.0667, (1.544, 56.09)),
    (-1.86351, 0.45007, None),
    (-0.39266, 0.23506, (1.642, 22.46)),
    (-0.68328, 0.025, None),  # 5
    (1.15823, 1.13559, (1.544, 56.09)),
    (2.9662, 0.16168, None),
    (0.0, 0.2, (1.517, 64.13)),
    (0.0, 0.70002, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A18
    2: (-2.106492, -6.754296e-02, 6.294665e-02, -2.047452e-01, -8.475698e-01, 3.189158e+00, -4.412462e+00, 2.186575e+00, 0.0),
    3: (0.4299803, -1.508778e-01, 3.752543e-01, -3.62959e+00, 1.357648e+01, -2.510172e+01, 2.500327e+01, -1.288695e+01, 2.694394e+00),
    4: (-1.598743, 1.275702e+00, -7.907872e+00, 2.819797e+01, -5.467939e+01, 6.205611e+01, -4.132986e+01, 1.50026e+01, -2.297431e+00),
    5: (-2.757916, 1.140281e-01, -9.716749e-01, 2.946014e+00, -2.13909e+00, -1.13876e+00, 2.126069e+00, -7.837237e-01, 3.570174e-02),
    6: (-0.3519144, -8.446172e-01, 1.348178e+00, -1.681777e+00, 6.60941e-01, 1.163367e+00, -1.849423e+00, 1.043454e+00, -2.187935e-01),
    7: (-2.9645, -8.658138e-02, 9.974273e-02, -1.529451e-01, 1.319258e-01, -6.499334e-02, 1.814197e-02, -2.664658e-03, 1.581428e-04),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6}  # number: front surface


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
