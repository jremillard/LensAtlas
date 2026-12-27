"""US9804361B2/embodiment-3: miniature camera lens, 4 elements, 2.276 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 2.276 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (39.99104629, 2.5, (1.544, 56.09)),  # 1
    (1.951140578, 2.268, None),
    (-5.590767151, 1.884, (1.549, 52.08)),
    (-2.741238193, 1.474, None),
    (0.0, 0.205, None),  # 5: stop
    (3.556361508, 1.539, (1.544, 56.09)),
    (-1.700019515, 0.255, None),
    (-1.700446048, 0.3, (1.642, 22.46)),
    (-6.831193743, 1.605, None),
    (0.0, 0.7, (1.517, 64.13)),  # 10
    (0.0, 1.3, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (25.23603, -4.214755e-04, 1.714665e-05, -2.551494e-07, 1.17852e-09),
    2: (-0.07091173, -2.169702e-03, -9.245681e-04, 2.12228e-04, -5.286495e-05),
    3: (0.9510579, -1.282011e-02, 1.114294e-03, -2.535941e-04, -2.462792e-05),
    4: (-1.781409, -3.999361e-03, -7.501831e-04, 1.354923e-05, 1.198942e-06),
    6: (1.745374, -3.108307e-03, -4.343323e-02, 6.434482e-02, -6.710438e-02),
    7: (0.1775174, -4.679386e-03, -3.787265e-02, 3.860467e-02, -1.58584e-02),
    8: (0.3642417, -3.580625e-02, -3.038253e-02, 6.969857e-02, -2.363778e-02),
    9: (-81.41127, -4.290278e-02, 2.732868e-02, 4.342533e-03, -2.879672e-03),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8}  # number: front surface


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
