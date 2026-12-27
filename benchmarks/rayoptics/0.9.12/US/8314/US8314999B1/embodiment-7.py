"""US8314999B1/embodiment-7: miniature camera lens, 4 elements, 3.34 mm, f/2.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 3.34 / 2.4

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.62387, 0.484, (1.544, 55.9)),  # 1
    (-40.4292, -0.031, None),
    (0.0, 0.402, None),  # 3: stop
    (-1.44497, 0.308, (1.634, 23.8)),
    (-2.10551, 0.685, None),  # 5
    (1.61368, 0.382, (1.544, 55.9)),
    (0.94423, 0.209, None),
    (0.87552, 0.461, (1.544, 55.9)),
    (1.2131, 0.5, None),
    (0.0, 0.3, (1.516, 64.1)),  # 10
    (0.0, 0.41, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-6.83027, 1.45801e-01, -2.77056e-01, 2.56101e-01, -4.62879e-01, -2.59904e-03, 0.0),
    2: (5.0, -1.36376e-01, -1.84989e-01, -1.54314e-02, 1.16863e-01, -4.67656e-02, 0.0),
    4: (2.15304, -3.40966e-02, 7.96106e-01, -8.20791e-01, 1.16252e+00, 3.59019e-02, 0.0),
    5: (4.19187, 5.09346e-02, 3.52119e-01, 1.62397e-02, 1.11557e-01, 1.38156e-02, 0.0),
    6: (-2.49545, -1.5171e-01, 7.80142e-02, -2.73728e-02, 5.56908e-03, -8.7419e-04, -4.22482e-04),
    7: (-6.18092, -3.82904e-02, -1.80537e-02, 2.03074e-02, -1.02078e-02, 2.27717e-03, -2.61454e-04),
    8: (-1.06358, -6.13319e-01, 5.65257e-01, -3.57623e-01, 1.20384e-01, -1.97775e-02, 1.27456e-03),
    9: (-1.88715, -3.12813e-01, 2.42385e-01, -1.20394e-01, 3.05183e-02, -3.7796e-03, 1.97613e-04),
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
