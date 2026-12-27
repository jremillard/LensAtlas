"""US9366845B2/embodiment-1: miniature camera lens, 7 elements, 3.89 mm, f/1.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 3.89 / 1.6

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.445, None),  # 1: stop
    (1.861, 0.713, (1.544, 55.9)),
    (-50.0, 0.07, None),
    (2.427, 0.22, (1.639, 23.5)),
    (1.376, 0.333, None),  # 5
    (5.287, 0.458, (1.544, 55.9)),
    (21.225, 0.101, None),
    (40.356, 0.369, (1.544, 55.9)),
    (-12.59, 0.241, None),
    (-1.936, 0.22, (1.639, 23.5)),  # 10
    (-2.793, 0.035, None),
    (2.402, 0.47, (1.544, 55.9)),
    (3.656, 0.27, None),
    (2.231, 0.603, (1.544, 55.9)),
    (1.413, 0.5, None),  # 15
    (0.0, 0.3, (1.517, 64.2)),
    (0.0, 0.116, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.1799, 1.8688e-03, -1.9898e-02, 5.0054e-02, -6.7256e-02, 4.454e-02, -1.1697e-02, 0.0),
    3: (-50.0, -1.1834e-01, 3.6425e-01, -5.0161e-01, 3.834e-01, -1.5437e-01, 2.4066e-02, 0.0),
    4: (-37.85, -1.6577e-01, 4.0582e-01, -5.183e-01, 3.8206e-01, -1.5562e-01, 2.6059e-02, 0.0),
    5: (-11.503, 1.0439e-01, -2.3155e-01, 4.9683e-01, -5.679e-01, 3.218e-01, -6.9334e-02, 0.0),
    6: (-22.211, -8.082e-03, -5.1877e-03, 2.7782e-02, -5.3704e-02, 2.6543e-02, -2.2918e-03, 0.0),
    7: (68.462, 3.9608e-03, -1.8838e-02, -1.2663e-02, -5.5376e-03, 1.5245e-04, 0.0, 0.0),
    8: (90.0, -2.3105e-02, -2.4258e-02, -8.3396e-03, 2.129e-03, 9.0359e-07, 0.0, 0.0),
    9: (46.815, -1.1729e-01, 1.2332e-01, -1.0768e-01, -1.1621e-01, 3.0776e-01, -2.0573e-01, 4.5153e-02),
    10: (0.65623, -4.5949e-02, 2.5817e-01, -4.2031e-01, 4.0009e-01, -1.7201e-01, 2.4454e-02, 0.0),
    11: (-3.7929, -1.7335e-01, 2.6799e-01, -2.9972e-01, 2.185e-01, -8.0671e-02, 1.1419e-02, 0.0),
    12: (-10.154, -4.7196e-02, 4.0538e-02, -8.283e-02, 4.9781e-02, -1.8431e-02, 3.1056e-03, 0.0),
    13: (-28.867, -4.4053e-03, 7.2044e-03, -2.6623e-02, 1.1357e-02, -1.7148e-03, 7.8603e-05, 0.0),
    14: (-1.274, -3.7988e-01, 1.9026e-01, -5.8409e-02, 1.3532e-02, -2.2718e-03, 2.3106e-04, -1.0297e-05),
    15: (-1.5032, -2.8152e-01, 1.6649e-01, -7.5287e-02, 2.2737e-02, -4.1787e-03, 4.1514e-04, -1.6939e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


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
