"""US9182572B2/embodiment-8: miniature camera lens, 5 elements, 3.74 mm, f/2.32. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 3.74 / 2.32

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.199, None),  # 1: stop
    (1.57, 0.784, (1.542, 62.9)),
    (-117.157, 0.254, None),
    (-1.444, 0.2, (1.639, 23.5)),
    (-2.973, 0.122, None),  # 5
    (2.684, 0.353, (1.544, 55.9)),
    (8.081, 0.457, None),
    (-1.423, 0.382, (1.639, 23.5)),
    (-2.227, 0.03, None),
    (1.353, 0.75, (1.565, 40)),  # 10
    (1.258, 0.726, None),
    (0.0, 0.3, (1.517, 64.2)),
    (0.0, 0.185, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-1.0952, -2.5246e-03, 1.8483e-01, -7.2096e-01, 1.2933e+00, -1.2272e+00, 4.4167e-01, 0.0),
    3: (-1.0, -5.2545e-02, -5.1851e-01, 2.2433e+00, -6.169e+00, 8.0819e+00, -3.8126e+00, 0.0),
    4: (-5.2055, 3.1982e-02, -4.9692e-01, 1.7601e+00, -4.1847e+00, 6.5047e+00, -4.2547e+00, 6.9786e-01),
    5: (-42.225, -2.7792e-02, -2.4175e-01, 1.4389e+00, -3.1196e+00, 3.784e+00, -2.0656e+00, 4.2724e-01),
    6: (-2.8329, -1.3163e-01, -1.2346e-01, 2.2078e-01, -2.936e-01, 1.0145e-01, 5.9871e-03, -1.7676e-02),
    7: (-1.0, 6.2298e-02, -2.8878e-01, 3.7814e-01, -3.059e-01, 1.4112e-01, -3.4219e-02, 1.4578e-03),
    8: (-25.844, -1.5142e-01, 5.9924e-01, -1.672e+00, 2.4838e+00, -2.0156e+00, 8.6405e-01, -1.5678e-01),
    9: (-0.31327, 4.1509e-02, 3.2482e-02, -2.2542e-01, 3.2208e-01, -1.9167e-01, 5.2011e-02, -5.3565e-03),
    10: (-12.838, -1.3474e-01, -1.1209e-02, 5.451e-02, -2.6373e-02, 5.9794e-03, -6.7708e-04, 3.0829e-05),
    11: (-5.4605, -9.8217e-02, 4.2843e-02, -1.5809e-02, 4.0173e-03, -6.6904e-04, 6.3729e-05, -2.491e-06),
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
