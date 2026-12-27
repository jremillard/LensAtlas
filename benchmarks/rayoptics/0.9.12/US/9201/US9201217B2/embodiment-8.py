"""US9201217B2/embodiment-8: miniature camera lens, 5 elements, 3.56 mm, f/2.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 3.56 / 2.4

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.21, None),  # 1: stop
    (1.428, 0.5, (1.535, 55.7)),
    (8.1, 0.13, None),
    (22.0009, 0.28, (1.633, 23.6)),
    (2.8724, 0.23, None),  # 5
    (6.0884, 0.65, (1.535, 55.7)),
    (63.8977, 0.35, None),
    (230.3037, 0.73, (1.546, 55.9)),
    (-0.9539, 0.38, None),
    (-0.541, 0.43, (1.535, 55.7)),  # 10
    (-1.9645, 0.1, None),
    (0.0, 0.21, (1.517, 64)),
    (0.0, 0.48, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A18
    2: (-0.6578, 3.4524e-02, 1.2926e-02, -3.0806e-02, 1.0897e-01, -1.3582e-01, -4.9099e-02, 0.0, 0.0),
    3: (89.8228, -1.3497e-01, 2.5492e-01, -6.9803e-01, 6.5039e-01, -1.8459e-01, -3.8896e-01, 0.0, 0.0),
    4: (16.1643, -2.012e-01, 4.7034e-01, -6.7234e-01, 2.9515e-01, 9.5841e-03, -3.3782e-02, 0.0, 0.0),
    5: (-34.651, 1.1854e-02, 2.8866e-01, -3.7545e-01, 4.0131e-01, -3.333e-01, 2.061e-01, 0.0, 0.0),
    6: (29.366, -2.0762e-01, 4.5025e-02, 2.6059e-01, -1.1118e+00, 1.588e+00, -9.4841e-01, 0.0, 0.0),
    7: (90.0, -2.2209e-01, 6.6131e-02, -6.6752e-02, -1.2553e-01, 1.8342e-01, -7.9074e-02, 0.0, 0.0),
    8: (89.8223, -2.9862e-01, -5.4218e-02, 1.898e-01, -1.7956e-01, -1.8929e-01, 3.259e-01, -1.048182e-01, 0.0),
    9: (-0.9702, -1.1164e-02, 7.0349e-02, -5.8148e-02, 1.0637e-02, 3.1064e-03, 2.1374e-03, -7.4056e-04, 0.0),
    10: (-1.8531, 3.2119e-01, -1.3691e-01, -9.7937e-02, 1.0251e-01, -5.3705e-03, -2.8438e-02, 1.2359e-02, -1.5646e-03),
    11: (-23.1035, 2.2841e-01, -1.7178e-01, 5.9291e-02, -9.8722e-03, 2.2058e-04, 1.6236e-04, -2.1011e-05, 8.03e-07),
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
