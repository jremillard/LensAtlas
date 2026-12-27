"""US8842375B1/embodiment-1: miniature camera lens, 5 elements, 3.81 mm, f/2.08. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 3.81 / 2.08

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.305, None),  # 1: stop
    (1.556, 0.5, (1.544, 55.9)),
    (4.055, 0.353, None),
    (3.757, 0.24, (1.634, 23.8)),
    (2.049, 0.147, None),  # 5
    (17.295, 0.527, (1.544, 55.9)),
    (-2.151, 0.258, None),
    (-1.095, 0.35, (1.634, 23.8)),
    (-1.579, 0.169, None),
    (2.081, 1.014, (1.535, 56.3)),  # 10
    (1.6, 0.421, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.645, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-3.8814, 1.3502e-01, -1.666e-02, 9.1831e-03, -2.5708e-02, 7.8935e-02, -5.4859e-02, 0.0),
    3: (-1.0, -1.0612e-02, -1.4141e-02, 1.056e-01, -2.9967e-01, 3.4546e-01, -1.8784e-01, 0.0),
    4: (-76.928, -7.707e-02, -2.1298e-01, 5.6413e-02, 2.0029e-01, -3.6115e-01, 1.4857e-01, 0.0),
    5: (2.3787, -2.3682e-01, 1.8532e-01, -3.9618e-01, 5.3705e-01, -4.352e-01, 1.3083e-01, 0.0),
    6: (-11.528, -3.3851e-02, 4.7081e-02, 1.1803e-01, -1.3426e-01, 3.5394e-02, 0.0, 0.0),
    7: (-3.3563, -7.3936e-02, -1.5302e-01, 4.1866e-01, -2.2857e-01, 3.6293e-02, 0.0, 0.0),
    8: (-2.8781, 2.1308e-02, -6.4107e-01, 1.5267e+00, -1.3472e+00, 5.4924e-01, -8.7706e-02, 0.0),
    9: (-6.9156, -3.7635e-01, 3.4173e-01, -1.4788e-01, 8.514e-02, -3.6204e-02, 5.4997e-03, 0.0),
    10: (-13.117, -3.5199e-01, 2.6656e-01, -1.5065e-01, 5.32e-02, -9.1133e-03, 4.8276e-04, 1.8836e-05),
    11: (-0.62396, -2.264e-01, 1.0259e-01, -3.9474e-02, 1.0208e-02, -1.6942e-03, 1.6086e-04, -6.7564e-06),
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
