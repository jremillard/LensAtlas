"""US9864165B2/embodiment-2: miniature camera lens, 5 elements, 7.01 mm, f/2.82. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 7.01 / 2.82

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.539, None),  # 1: stop
    (1.686, 0.902, (1.544, 55.9)),
    (33.669, 0.2, None),
    (25.778, 0.48, (1.65, 21.4)),
    (2.604, 0.82, None),  # 5
    (-150.369, 0.393, (1.65, 21.4)),
    (-7.076, 0.393, None),
    (-5.194, 0.3, (1.535, 55.7)),
    (77.399, 0.999, None),
    (-2.513, 0.566, (1.535, 55.7)),  # 10
    (-3.823, 0.3, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.683, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-5.2429, 1.2327e-01, -6.7246e-02, 7.7497e-02, -7.2101e-02, 4.0658e-02, -8.8108e-03),
    3: (-35.69, -1.184e-01, 2.9326e-01, -4.2076e-01, 4.214e-01, -2.3188e-01, 4.9883e-02),
    4: (-90.0, -1.7225e-01, 5.1492e-01, -8.4676e-01, 9.4727e-01, -6.0545e-01, 1.5449e-01),
    5: (5.2455, -9.815e-02, 2.7713e-01, -3.1811e-01, 2.4628e-01, -1.4301e-01, 9.0578e-03),
    6: (-90.0, -6.1368e-02, 5.6028e-03, 1.6829e-01, -1.0807e-01, 1.8915e-02, 0.0),
    7: (-30.961, -1.1799e-01, 1.6919e-02, 8.2853e-02, 1.5261e-02, -1.9074e-02, 0.0),
    8: (6.4184, -9.9168e-02, -1.6075e-01, 2.5737e-01, -4.2337e-02, -6.6913e-02, 2.6262e-02),
    9: (-90.0, 3.7169e-03, -1.1982e-01, 2.0491e-01, -1.2241e-01, 3.1909e-02, -3.203e-03),
    10: (0.92207, -3.3735e-02, 3.4833e-02, -1.2486e-02, 9.8254e-03, -3.5615e-03, 4.538e-04),
    11: (1.4504, -7.1562e-02, 3.2972e-02, -1.0747e-02, 3.0557e-03, -4.9292e-04, 2.2307e-05),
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
