"""US8441746B2/embodiment-1: miniature camera lens, 6 elements, 1.16 mm, f/2.05. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.16 / 2.05

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (10.051, 1.04, (1.804, 46.6)),  # 1
    (2.732, 2.143, None),
    (-4.2594, 3.877, (1.634, 23.8)),
    (-2.11531, 0.1, None),
    (0.0, 0.172, None),  # 5: stop
    (-1.67296, 1.097, (1.544, 55.9)),
    (-1.91527, 0.1, None),
    (3.9528, 1.127, (1.544, 55.9)),
    (-1.30447, 0.1, None),
    (-0.9562, 0.482, (1.634, 23.8)),  # 10
    (6.2069, 0.1, None),
    (5.247, 1.562, (1.544, 55.9)),
    (-1.39733, 0.5, None),
    (0.0, 0.3, (1.516, 64.1)),
    (0.0, 0.5, None),  # 15
    (0.0, 0.4, (1.516, 64.1)),
    (0.0, 0.396, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (-18.3603, -1.10912e-02, 1.73853e-03, -1.02019e-04, 8.72225e-07, -1.01587e-25),
    4: (-12.6244, -5.0151e-02, 6.71058e-02, -4.4442e-02, 1.14289e-02, -1.01617e-25),
    6: (-0.451463, 1.61062e-01, -2.69888e-01, 3.14872e-01, -2.07206e-01, -1.01617e-25),
    7: (0.726299, -6.93195e-02, 3.7645e-02, -4.51197e-03, 7.87134e-03, -1.01617e-25),
    8: (-18.9351, -7.59803e-02, -1.08313e-03, -1.26653e-03, 1.44193e-03, -1.01617e-25),
    9: (-3.56827, -5.01832e-02, -1.96329e-02, 6.74736e-03, -1.67452e-03, -1.01617e-25),
    10: (-1.86678, 3.53435e-02, -1.94252e-03, -7.84421e-03, 2.072e-03, -1.01618e-25),
    11: (4.08173, 1.98777e-02, 2.53019e-04, -1.56275e-03, -1.24234e-04, 0.0),
    12: (-1.04401, 7.39656e-03, -1.71646e-03, 1.47697e-03, -3.42319e-04, 0.0),
    13: (-1.8416, 1.09471e-02, 3.19449e-03, -1.81703e-03, 5.29497e-04, -1.0162e-25),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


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
