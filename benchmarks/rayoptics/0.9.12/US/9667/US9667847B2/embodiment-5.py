"""US9667847B2/embodiment-5: miniature camera lens, 4 elements, 4.63 mm, f/2.45. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
OBJECT_DISTANCE = 500.0
STOP = 3
EPD = 4.63 / 2.45

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.216, 0.818, (1.528, 55.7)),  # 1
    (-2.647, -0.094, None),
    (0.0, 0.144, None),  # 3: stop
    (-4.187, 0.23, (1.621, 23.5)),
    (1.95, 1.564, None),  # 5
    (-2.0, 0.25, (1.621, 23.5)),
    (-1.614, 0.169, None),
    (-1.168, 0.303, (1.537, 55.9)),
    (-2.826, 0.3, None),
    (0.0, 0.21, (1.51, 64.2)),  # 10
    (0.0, 0.289, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-2.5527, 1.569e-01, -1.9574e-03, -1.2157e-01, 2.3247e-01, -1.9964e-01, 2.1385e-02),
    2: (-9.4519, -3.2202e-02, 4.1278e-01, -1.242e+00, 1.7345e+00, -1.2743e+00, 3.7837e-01),
    4: (-16.221, -5.3186e-02, 6.057e-01, -1.2281e+00, 7.961e-01, 6.9729e-01, -7.6602e-01),
    5: (1.1588, 3.3235e-02, -3.3824e-02, 2.8216e+00, -1.16e+01, 2.1676e+01, -1.4256e+01),
    6: (0.1233, -3.4617e-01, -1.4592e-01, 2.0264e+00, -9.3153e+00, 1.378e+01, -6.2103e+00),
    7: (-18.503, -2.6799e-01, 1.4534e+00, -4.8753e+00, 6.5188e+00, -4.1532e+00, 1.1507e+00),
    8: (0.015259, 1.3123e+00, -1.603e+00, 5.0132e-01, 8.1525e-01, -8.5878e-01, 2.7569e-01),
    9: (-1.1926, 4.6841e-01, -7.4439e-01, 5.383e-01, -2.1704e-01, 4.2334e-02, -2.6762e-03),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8}  # number: front surface


def build(table, epd, distance=1e10, first=1):
    """Surfaces of the lens from number `first` on."""
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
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


lens = build(ROWS, EPD, distance=OBJECT_DISTANCE)
out = {"f": first_order(lens).efl}
# From surface 9, the last one with power.
out["bf"] = first_order(build(ROWS, EPD)).bfl + sum(thickness for _, thickness, _ in ROWS[8:-1])
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = first_order(build(pair, 0.1, first=front)).efl
print(json.dumps(out))
