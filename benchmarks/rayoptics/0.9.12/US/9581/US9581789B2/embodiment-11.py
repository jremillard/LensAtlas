"""US9581789B2/embodiment-11: miniature camera lens, 5 elements, 5.53 mm, f/3.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 5.53 / 3.2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.374, 0.758, (1.544, 55.9)),  # 1
    (45.995, 0.031, None),
    (0.0, 0.019, None),  # 3: stop
    (82.637, 0.361, (1.64, 23.3)),
    (2.876, 0.277, None),  # 5
    (-26.613, 0.494, (1.639, 23.5)),
    (-11.291, 0.059, None),
    (-9.114, 0.359, (1.514, 56.8)),
    (88.675, 1.278, None),
    (-2.757, 0.479, (1.535, 55.7)),  # 10
    (-24.528, 0.3, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.502, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-5.7654, 2.5795e-01, -2.4849e-01, 2.4507e-01, -1.9675e-01, 9.1014e-02, -2.7595e-02),
    2: (-35.082, -1.0447e-01, 1.2135e-01, -3.7799e-02, -8.4338e-02, 4.3908e-02, -5.5258e-03),
    4: (10.254, -1.804e-02, 1.5924e-01, 6.0597e-01, -2.5529e+00, 3.5472e+00, -1.7504e+00),
    5: (-0.23143, 1.3401e-01, 9.1214e-02, 1.3194e+00, -5.0213e+00, 9.3781e+00, -6.3257e+00),
    6: (45.106, -1.4119e-01, 3.1697e-01, -3.2851e-01, 7.7854e-01, -5.2973e-01, 0.0),
    7: (-1.7476, -3.7925e-01, 1.4551e+00, -3.6285e+00, 4.8626e+00, -2.4732e+00, 0.0),
    8: (-34.179, -1.8349e-01, 1.1412e+00, -2.74e+00, 1.7387e+00, 1.6776e+00, -1.8365e+00),
    9: (90.0, 1.5514e-01, 1.8665e-01, -9.4354e-01, 1.1952e+00, -6.7143e-01, 1.4435e-01),
    10: (-31.616, -2.1533e-01, 1.6816e-01, -5.5603e-02, 1.2342e-03, -1.8231e-03, 1.18e-03),
    11: (-0.99922, -9.7426e-02, 2.4235e-02, 1.2008e-02, -9.8865e-03, 1.8653e-03, -9.5914e-05),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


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
