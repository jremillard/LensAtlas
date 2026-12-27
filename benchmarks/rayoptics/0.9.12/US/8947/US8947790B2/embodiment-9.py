"""US8947790B2/embodiment-9: miniature camera lens, 5 elements, 3.34 mm, f/2.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 3.34 / 2.2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.175, None),  # 1: stop
    (1.571, 0.553, (1.54, 56.1)),
    (2.695, 0.077, None),
    (2.146, 0.33, (1.583, 30.2)),
    (2.209, 0.218, None),  # 5
    (12.032, 0.423, (1.572, 56)),
    (-5.74, 0.43, None),
    (-7.653, 0.481, (1.65, 21.4)),
    (6.51, 0.05, None),
    (1.345, 0.879, (1.544, 55.9)),  # 10
    (1.397, 0.4, None),
    (0.0, 0.2, (1.517, 64.2)),
    (0.0, 0.256, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.13353, -1.1792e-02, 6.3775e-02, -1.9325e-01, 3.2094e-01, -3.1732e-01, 1.4526e-01, -6.9053e-07),
    3: (-24.434, -7.3289e-02, -1.693e-01, 6.7357e-01, -1.4503e+00, 1.3101e+00, -2.2165e-01, 1.0587e-06),
    4: (-3.8789, -2.5578e-01, -7.5585e-02, 5.533e-01, -1.1673e+00, 1.0342e+00, -1.2413e-01, -1.0539e-06),
    5: (-1.6887, -8.6363e-02, -1.4093e-01, 2.4801e-01, -7.6793e-02, -2.5887e-01, 2.7252e-01, 4.4987e-06),
    6: (-30.0, -1.6255e-02, -1.8234e-01, -2.3775e-01, 2.0722e+00, -5.0208e+00, 5.2993e+00, -1.9572e+00),
    7: (-29.895, -2.7039e-02, -9.9034e-02, -5.7172e-01, 1.9151e+00, -2.6686e+00, 1.749e+00, -3.7724e-01),
    8: (-30.0, 2.8221e-01, -6.3393e-01, 5.7905e-01, -4.0497e-01, 1.4576e-01, -2.9333e-02, 9.1698e-03),
    9: (-30.0, 8.0963e-02, -1.4789e-01, 9.0568e-02, -3.9053e-02, 1.2076e-02, -2.1652e-03, 1.6066e-04),
    10: (-1.0244, -3.5987e-01, 2.0015e-01, -7.1674e-02, 1.6737e-02, -2.4304e-03, 1.9946e-04, -7.1057e-06),
    11: (-1.8146, -1.7868e-01, 9.1916e-02, -3.9046e-02, 1.1299e-02, -1.9553e-03, 1.8011e-04, -6.7595e-06),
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
