"""US8358475B2/embodiment-7: miniature camera lens, 4 elements, 2.08 mm, f/2.65. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 2.08 / 2.65

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.67088, 0.337, (1.544, 55.9)),  # 1
    (-17.6636, 0.116, None),
    (0.0, 0.393, None),  # 3: stop
    (-1.26165, 0.28, (1.632, 23.4)),
    (-1.32381, 0.05, None),  # 5
    (1.29778, 0.296, (1.544, 55.9)),
    (1.3364, 0.317, None),
    (0.89306, 0.32, (1.544, 55.9)),
    (0.87123, 0.4, None),
    (0.0, 0.3, (1.517, 64.2)),  # 10
    (0.0, 0.154, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-1.18567, -1.23058e-01, 1.01511e-01, -8.87227e-01, 4.75244e-01, 9.03393e-01, 4.67125e-01),
    2: (3.0, -1.3985e-01, -1.98799e-01, -3.10685e-01, 4.1443e+00, -5.32294e+00, 2.71994e+00),
    4: (-1.49994, 1.09641e-01, 1.30853e+00, -2.05293e+00, -4.84885e+00, 9.28536e+00, -4.50963e+00),
    5: (-12.381, -3.75391e-01, 8.44032e-01, 7.61423e-01, -2.1296e+00, 7.09776e-01, -3.61442e-01),
    6: (-0.220674, -2.56182e-01, 1.78359e-02, 8.02727e-02, -1.07003e-01, 4.12465e-02, -1.06896e-02),
    7: (-0.95234, -2.44175e-01, 8.07598e-02, -1.55546e-02, -1.41286e-02, 4.82046e-03, -3.23944e-03),
    8: (-1.22145, -4.94208e-01, 2.47362e-01, -1.86934e-01, 5.38811e-02, -3.04009e-03, -2.50595e-04),
    9: (-1.01261, -4.66458e-01, 2.02558e-01, -9.80447e-02, 1.52246e-02, -2.42882e-03, 1.5457e-03),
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
