"""US12306465B2/embodiment-7: miniature camera lens, 5 elements, 6.26 mm, f/1.29. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 6.26 / 1.29

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.06, None),  # 1: stop
    (5.301, 2.3, (1.544, 56)),
    (-9.3053, 0.667, None),
    (-5.6068, 1.0, (1.686, 18.4)),
    (4.8222, 0.304, None),  # 5
    (3.5862, 2.018, (1.614, 26)),
    (-5.6318, 0.12, None),
    (4.3968, 1.0, (1.66, 20.4)),
    (-16.7045, 0.176, None),
    (-6.9429, 0.5, (1.669, 19.5)),  # 10
    (3.8485, 1.668, None),
    (0.0, 0.3, (1.517, 64.2)),
    (0.0, 0.283, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.161374, -2.18564e-03, 1.9254e-04, -2.16876e-04, 3.77802e-05, -3.52234e-06, 0.0, 0.0),
    3: (-23.7685, -2.25021e-03, -1.2611e-03, 5.84861e-05, 5.44534e-06, -6.40235e-07, 0.0, 0.0),
    4: (0.845288, 2.22072e-03, -1.69965e-03, 2.3423e-04, -2.85784e-06, -1.72473e-07, -9.87414e-09, 0.0),
    5: (-10.0089, -6.46422e-03, -3.39688e-04, 1.77887e-05, 1.83601e-06, 1.31664e-07, -8.87949e-09, 0.0),
    6: (-1.34954, -7.44145e-03, 7.04829e-04, -1.04192e-04, -3.19019e-06, 4.50742e-07, 1.47948e-08, 0.0),
    7: (0.303018, 4.06662e-03, -5.30715e-05, -2.17525e-05, 6.91647e-07, 2.34415e-08, 6.97852e-09, 0.0),
    8: (-12.2416, 8.53814e-03, -2.72643e-03, -1.38094e-05, 1.52897e-05, 1.26152e-06, -1.16087e-07, 0.0),
    9: (7.30657, 4.9088e-04, -8.48201e-05, -5.23069e-05, 2.57468e-06, 7.68682e-07, -3.80773e-08, 0.0),
    10: (4.16272, 4.50115e-03, 6.64432e-04, 5.04082e-05, -2.59199e-06, -5.23748e-07, -1.79023e-08, 4.8326e-09),
    11: (-6.62515, 6.03839e-03, -1.39423e-03, 1.11477e-04, 7.17519e-06, -1.92828e-06, 7.98211e-08, -6.89073e-10),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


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
