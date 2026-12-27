"""US9690073B2/embodiment-4: miniature camera lens, 3 elements, 2.89 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
OBJECT_DISTANCE = 3000.0
STOP = 1
EPD = 2.89 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.025, None),  # 1: stop
    (2.998988, 0.893, (1.544, 56.09)),
    (-2.159869, 0.682, None),
    (-0.401292, 0.215, (1.642, 22.46)),
    (-0.635803, 0.025, None),  # 5
    (1.397267, 1.444, (1.544, 56.09)),
    (4.15613, 0.115, None),
    (0.0, 0.2, (1.517, 64.13)),
    (0.0, 0.7, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (1.362696, -1.061802e-01, 1.443026e-01, -1.855754e+00, 1.030755e+01, -3.800603e+01, 8.939147e+01, -1.287995e+02, 1.029344e+02, -3.486733e+01),
    3: (-16.07824, -3.186043e-01, 3.892705e-01, -1.650198e+00, 6.535161e+00, -1.658255e+01, 2.569899e+01, -2.370893e+01, 1.195833e+01, -2.541992e+00),
    4: (-1.779113, 7.275449e-01, -2.157641e+00, 6.151816e+00, -9.76407e+00, 8.106311e+00, -2.40339e+00, -1.223613e+00, 1.147289e+00, -2.557074e-01),
    5: (-3.128736, -2.388256e-01, 2.301212e+00, -8.689047e+00, 2.353544e+01, -4.084789e+01, 4.443919e+01, -2.949477e+01, 1.095734e+01, -1.749401e+00),
    6: (-0.1005235, -6.439017e-01, 1.331801e+00, -2.924987e+00, 4.925219e+00, -5.939244e+00, 4.868202e+00, -2.564171e+00, 7.802818e-01, -1.043312e-01),
    7: (-2.890826, -7.999813e-02, 9.268036e-03, 5.818126e-02, -7.513945e-02, 4.40845e-02, -1.422997e-02, 2.510706e-03, -2.131331e-04, 5.517283e-06),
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
