"""US9207435B2/embodiment-6: miniature camera lens, 5 elements, 3.76 mm, f/2.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 3.76 / 2.1

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.297, None),  # 1: stop
    (1.332, 0.562, (1.544, 55.9)),
    (8.792, 0.14, None),
    (-3.038, 0.2, (1.632, 23.4)),
    (-8.429, 0.337, None),  # 5
    (7.4, 0.298, (1.64, 23.3)),
    (9.729, 0.56, None),
    (-12.056, 0.355, (1.632, 23.4)),
    (31.023, 0.1, None),
    (2.009, 0.917, (1.544, 55.9)),  # 10
    (1.487, 0.4, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.274, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.0011418, -3.0285e-02, 1.2421e-01, -3.732e-01, 5.1006e-01, -4.1335e-01, 4.1498e-02, 0.0),
    3: (-1.0, -4.3728e-02, -3.468e-01, 1.1496e+00, -2.1985e+00, 2.0141e+00, -7.1908e-01, 0.0),
    4: (-14.956, -4.6482e-02, 8.3154e-02, 6.9764e-01, -1.8239e+00, 2.0208e+00, -7.5267e-01, 0.0),
    5: (-23.704, 3.4873e-02, 2.5819e-01, 6.6608e-03, 5.178e-02, -3.7951e-01, 5.3072e-01, 0.0),
    6: (-30.0, -2.1418e-01, -2.2812e-01, -1.0228e-01, 3.1619e+00, -8.9927e+00, 1.0256e+01, -4.1666e+00),
    7: (-30.0, -1.6868e-01, -9.5857e-03, -8.4282e-01, 2.9916e+00, -4.5466e+00, 3.3032e+00, -9.0443e-01),
    8: (0.93298, 3.6295e-01, -7.3926e-01, 7.8023e-01, -5.9882e-01, 2.6367e-01, -6.1544e-02, 6.968e-03),
    9: (-1.0, 1.4248e-01, -2.0075e-01, 1.1847e-01, -5.8052e-02, 2.09e-02, -4.1911e-03, 3.3448e-04),
    10: (-1.6714, -3.8408e-01, 2.5401e-01, -1.0117e-01, 2.608e-02, -4.1747e-03, 3.7685e-04, -1.4739e-05),
    11: (-4.1055, -1.693e-01, 1.0709e-01, -5.41e-02, 1.7629e-02, -3.3697e-03, 3.4166e-04, -1.4087e-05),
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
