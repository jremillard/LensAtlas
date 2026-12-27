"""US10678025B2/embodiment-2: wide-angle lens, 7 elements, 3.12 mm, f/2.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 3.12 / 2.3

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-10.455, 0.567, (1.534, 55.9)),  # 1
    (-22.8, 0.177, None),
    (3.605, 0.235, (1.669, 19.5)),
    (4.925, 0.235, None),
    (0.0, 0.045, None),  # 5: stop
    (-45.613, 0.737, (1.544, 56)),
    (-1.408, 0.037, None),
    (4.217, 0.271, (1.66, 20.4)),
    (2.025, 0.583, None),
    (-1.932, 0.742, (1.544, 56)),  # 10
    (-0.788, 0.032, None),
    (-3.229, 0.394, (1.582, 30.2)),
    (-9077.218, 0.269, None),
    (1.936, 0.283, (1.544, 56)),
    (0.878, 0.55, None),  # 15
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.481, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-24.653, 4.092e-02, -1.6993e-02, 6.4816e-03, -2.4547e-03, 4.3491e-04, 0.0, 0.0),
    2: (-61.316, 6.103e-02, -7.071e-02, 3.326e-02, -8.6303e-03, 1.2154e-03, -1.6554e-05, 0.0),
    3: (-7.0729, -5.0886e-03, -1.5482e-01, 7.2983e-02, 6.9565e-02, -3.7959e-02, 5.5491e-03, 0.0),
    4: (-5.1057, -3.1072e-03, -1.6211e-01, 1.926e-01, -3.8814e-02, 2.9148e-02, 0.0, 0.0),
    6: (-98.569, -6.0179e-02, -7.3118e-02, -7.2839e-02, -7.0862e-02, 0.0, 0.0, 0.0),
    7: (-0.93688, 5.0482e-03, -1.7671e-01, 1.9012e-01, -1.8841e-01, 0.0, 0.0, 0.0),
    8: (-2.5305, -1.0167e-01, 6.0455e-02, -3.3531e-02, 2.5211e-02, -1.8248e-02, 0.0, 0.0),
    9: (-8.3658, -6.7642e-02, 9.1711e-02, -8.7922e-02, 5.3739e-02, -1.7873e-02, 2.5271e-03, 0.0),
    10: (-3.2055, -1.8424e-01, 1.5291e-01, -8.3009e-02, 1.1961e-01, -8.4433e-02, 2.7156e-02, -3.4967e-03),
    11: (-3.8467, -3.9248e-01, 6.2726e-01, -7.4175e-01, 5.27e-01, -1.8046e-01, 2.311e-02, 3.0233e-04),
    12: (1.8942, 1.6992e-01, -4.5392e-02, -8.6726e-02, 9.5655e-02, -4.3475e-02, 9.7742e-03, -8.961e-04),
    13: (-97.199, 6.1043e-02, -5.142e-02, 1.4121e-02, -1.0385e-03, -2.4058e-04, 5.3404e-05, -3.1744e-06),
    14: (-5.7316, -1.2456e-01, 5.9353e-02, -2.1154e-02, 4.8139e-03, -6.2599e-04, 4.2626e-05, -1.1859e-06),
    15: (-4.1385, -8.4247e-02, 3.5328e-02, -1.1041e-02, 2.1873e-03, -2.6003e-04, 1.6853e-05, -4.5698e-07),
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
