"""US9201217B2/embodiment-11: miniature camera lens, 5 elements, 3.37 mm, f/2.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 3.37 / 2.4

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.15, None),  # 1: stop
    (1.5243, 0.52, (1.546, 55.9)),
    (-4.6, 0.033, None),
    (-3.0806, 0.28, (1.584, 30.1)),
    (28.9911, 0.24, None),  # 5
    (-47.8724, 0.28, (1.633, 23.6)),
    (4.6105, 0.17, None),
    (-4.8489, 1.0, (1.546, 55.9)),
    (-0.7867, 0.58, None),
    (-0.5814, 0.58, (1.546, 55.9)),  # 10
    (-1.9108, 0.1, None),
    (0.0, 0.21, (1.517, 64)),
    (0.0, 0.48, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A18
    2: (-2.4549, 7.6413e-02, -3.4373e-02, -5.5263e-02, 7.04e-02, -3.6315e-01, 1.6045e-01, 0.0, 0.0),
    3: (-90.0, -3.5832e-02, 2.0348e-01, -6.5808e-01, 5.9056e-01, -2.4534e-01, 1.1568e-01, 0.0, 0.0),
    4: (-37.7122, 2.086e-02, 3.4524e-01, -7.7541e-01, 6.1952e-01, 4.1722e-01, -4.0215e-01, 0.0, 0.0),
    5: (90.0, -9.0358e-02, 9.8685e-02, -3.9379e-01, 4.3136e-01, -5.4791e-01, 1.2179e-01, 0.0, 0.0),
    6: (90.0, -6.7089e-01, 2.2219e-01, -6.3976e-02, -1.3495e+00, 2.2596e+00, -9.1512e-01, 0.0, 0.0),
    7: (-40.6081, -4.9191e-01, 6.5081e-01, -2.9957e-01, -1.6327e-01, 1.1289e-01, 8.0987e-02, 0.0, 0.0),
    8: (9.5874, -2.0214e-01, 2.5223e-01, 4.3955e-01, -4.2259e-01, -1.378e+00, 2.2143e+00, -9.823062e-01, 0.0),
    9: (-2.5706, -1.8374e-01, 1.4802e-01, -6.0734e-02, 3.3157e-02, -9.3996e-03, -1.081e-02, 2.598355e-03, 0.0),
    10: (-3.4503, 1.3685e-01, -2.531e-03, -1.5178e-01, 1.0973e-01, -3.1688e-03, -2.8247e-02, 1.1931e-02, -1.513e-03),
    11: (-31.4395, 1.9479e-01, -1.4606e-01, 5.1308e-02, -8.9341e-03, 2.7709e-04, 1.4795e-04, -2.2012e-05, 9.97e-07),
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
