"""US9817211B2/embodiment-3: miniature camera lens, 4 elements, 1.989 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 1.989 / 2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.065, None),  # 1
    (0.0, -0.065, None),  # 2: stop
    (1.286, 0.514, (1.535, 56)),
    (-5.877, 0.221, None),
    (-1.394, 0.216, (1.634, 23.9)),  # 5
    (-10.449, 0.05, None),
    (-2.825, 0.553, (1.544, 56)),
    (-0.507, 0.028, None),
    (1.49, 0.312, (1.535, 56)),
    (0.45, 0.415, None),  # 10
    (0.0, 0.21, (1.517, 64.167)),
    (0.0, 0.381, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (-1.3638, -1.324e-02, 4.7416e-02, -4.9746e+00, 2.3934e+01, -4.9983e+01, 0.0),
    4: (33.214, -5.7987e-01, 3.892e-01, -5.6766e+00, 1.4216e+01, -1.3355e+01, 0.0),
    5: (0.65396, -1.2123e+00, 4.8624e-01, 6.1081e+00, -9.301e+00, 6.8476e+00, 0.0),
    6: (200.0, -6.3547e-01, 1.6854e+00, -1.3519e+00, 1.8098e-01, 1.3561e-01, 0.0),
    7: (13.359, 3.1843e-01, 3.0659e-01, -2.3347e+00, 4.7857e+00, -3.681e+00, 0.0),
    8: (-2.5115, 1.4102e-02, 4.8304e-02, -7.16e-01, 1.8764e+00, -9.4558e-01, 0.0),
    9: (-80.084, 9.2864e-02, -7.2466e-01, 8.1429e-01, -3.5767e-01, 5.7214e-02, 0.0),
    10: (-5.7195, -2.0165e-01, 1.2199e-01, -9.911e-02, 5.6611e-02, -1.85e-02, 2.513e-03),
}  # fmt: skip

ELEMENTS = {1: 3, 2: 5, 3: 7, 4: 9}  # number: front surface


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
