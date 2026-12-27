"""US9019635B2/embodiment-3: miniature camera lens, 6 elements, 4.7 mm, f/2.15. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 4.7 / 2.15

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.343, None),  # 1: stop
    (1.769, 0.736, (1.544, 55.9)),
    (18.606, 0.061, None),
    (8.797, 0.2, (1.64, 23.3)),
    (3.262, 0.645, None),  # 5
    (555.177, 0.349, (1.64, 23.3)),
    (48.407, 0.265, None),
    (-1.944, 0.27, (1.64, 23.3)),
    (-2.535, 0.04, None),
    (8.644, 1.024, (1.544, 55.9)),  # 10
    (-1.904, 0.651, None),
    (-1.884, 0.4, (1.535, 55.7)),
    (6.559, 0.5, None),
    (0.0, 0.2, (1.517, 64.2)),
    (0.0, 0.349, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (0.22474, -7.1456e-04, 1.4915e-04, 4.057e-03, -1.7592e-02, 1.9675e-02, -8.3635e-03),
    3: (-1.0, -4.8727e-02, 6.7362e-02, -1.415e-02, -4.3551e-02, 3.309e-02, -1.015e-02),
    4: (-30.0, -8.8131e-02, 1.6421e-01, -9.4452e-02, 2.1681e-03, 2.1906e-02, -8.6166e-03),
    5: (-5.6111, -2.2656e-02, 1.089e-01, -5.5332e-02, 1.5002e-02, 5.7736e-03, 3.0257e-03),
    6: (-1.0, -1.3685e-01, -1.526e-03, -1.1234e-02, 5.6229e-03, -1.212e-02, 1.034e-02),
    7: (-1.0, -9.4372e-02, -2.7784e-02, 1.4746e-02, -4.215e-03, -2.9557e-03, 2.2471e-03),
    8: (-1.0871, 1.999e-01, -1.8853e-01, 1.4272e-01, -7.6562e-02, 2.3202e-02, -3.2216e-03),
    9: (-1.1198, 1.1115e-01, -6.633e-02, 4.3891e-02, -2.056e-02, 4.865e-03, -4.3704e-04),
    10: (-1.0, -7.4083e-02, 4.3367e-02, -1.7435e-02, 3.3556e-03, -1.0226e-04, -2.8032e-05),
    11: (-3.5141, -3.1309e-02, 5.767e-03, 9.5278e-03, -4.457e-03, 7.6046e-04, -4.7332e-05),
    12: (-3.0583, -9.8918e-03, 8.1718e-03, -1.002e-03, 9.7938e-06, 5.7088e-06, -2.9919e-07),
    13: (-6.3232, -2.2745e-02, 4.8494e-03, -9.4339e-04, 1.0738e-04, -5.9247e-06, 1.1659e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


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
