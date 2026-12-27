"""US9817211B2/embodiment-4: miniature camera lens, 4 elements, 1.997 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 1.997 / 2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.0, None),  # 1
    (0.0, 0.0, None),  # 2: stop
    (1.888, 0.594, (1.544, 56)),
    (-1.549, 0.259, None),
    (-0.647, 0.226, (1.634, 23.9)),  # 5
    (-1.256, 0.03, None),
    (-3.226, 0.567, (1.544, 56)),
    (-0.533, 0.028, None),
    (1.911, 0.3, (1.535, 56)),
    (0.473, 0.405, None),  # 10
    (0.0, 0.21, (1.517, 64.167)),
    (0.0, 0.402, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (-3.3383, -1.4388e-01, -1.2716e-01, -2.9005e+00, 7.8056e+00, -8.4782e+00, -2.5473e+01),
    4: (3.0263, -3.1605e-01, -6.456e-02, 1.5285e+00, -5.6547e+00, 8.8967e+00, -5.9186e+00),
    5: (-1.7821, -1.7894e-01, 1.7896e-01, 8.4931e+00, -3.498e+01, 5.8353e+01, -3.5383e+01),
    6: (-2.4069, 4.6278e-01, -7.2142e-01, 2.5777e+00, -4.4221e+00, 1.8147e+00, 1.0531e+00),
    7: (9.8876, 2.5947e-01, -3.1865e-01, -2.4708e+00, 1.0012e+01, -1.4065e+01, 7.3561e+00),
    8: (-2.835, 1.8403e-01, -1.2572e+00, 3.1096e+00, -5.569e+00, 6.3269e+00, -2.6318e+00),
    9: (-140.03, 1.9241e-01, -1.3327e+00, 2.2686e+00, -2.1912e+00, 1.2177e+00, -3.1494e-01),
    10: (-5.7255, -1.6798e-01, 1.3981e-02, 6.7103e-02, -7.161e-02, 3.0848e-02, -5.55e-03),
}  # fmt: skip

ELEMENTS = {1: 3, 2: 5, 3: 7, 4: 9}  # number: front surface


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
