"""US11662551B2/embodiment-12: miniature camera lens, 4 elements, 2.34 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 2.34 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.084, None),  # 1: stop
    (2.694, 0.956, (1.639, 23.5)),
    (8.93, -0.069, None),
    (0.0, 0.305, None),
    (1.483, 0.299, (1.639, 23.5)),  # 5
    (1.974, 0.367, None),
    (-1.205, 0.531, (1.639, 23.5)),
    (-1.074, 0.025, None),
    (0.981, 0.479, (1.639, 23.5)),
    (0.814, 0.7, None),  # 10
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.174, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-91.0, 4.9954e-01, -2.4496e+00, 9.2981e+00, -2.4095e+01, 3.8024e+01, -3.2692e+01, 1.1675e+01, 0.0, 0.0),
    3: (-1.0, -2.4225e-01, -1.6115e-01, 9.9775e-01, -2.4531e+00, 3.3328e+00, -2.3311e+00, 6.6337e-01, 0.0, 0.0),
    5: (-1.0, -2.4083e-01, -2.5721e-01, -1.2573e+00, 5.4059e+00, -1.6311e+01, 3.0885e+01, -3.1588e+01, 1.6195e+01, -3.2859e+00),
    6: (-1.0, 1.8888e-01, -8.4217e-01, 1.1428e+00, -2.1601e+00, 4.117e+00, -4.6313e+00, 2.7257e+00, -7.7751e-01, 8.3794e-02),
    7: (-2.9618, 5.0961e-01, -1.4618e+00, 3.4624e+00, -4.2105e+00, 1.6314e+00, 2.0773e+00, -3.1191e+00, 1.6064e+00, -3.0129e-01),
    8: (-2.0, -1.7437e-01, 5.8118e-01, -1.3322e+00, 2.4488e+00, -3.5787e+00, 3.8429e+00, -2.5947e+00, 9.6193e-01, -1.4892e-01),
    9: (-2.1286, -6.3617e-01, 8.6517e-01, -1.1973e+00, 1.2556e+00, -9.0551e-01, 4.2681e-01, -1.2427e-01, 2.0213e-02, -1.4039e-03),
    10: (-2.0, -6.3431e-01, 6.2532e-01, -5.5813e-01, 3.8112e-01, -1.8641e-01, 6.1787e-02, -1.3023e-02, 1.5658e-03, -8.1471e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 5, 3: 7, 4: 9}  # number: front surface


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
