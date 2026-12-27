"""US10031317B2/embodiment-10: miniature camera lens, 3 elements, 5.07 mm, f/2.55. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 5.07 / 2.55

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.372, None),  # 1: stop
    (1.487, 0.619, (1.571, 52.9)),
    (-9.181, 0.094, None),
    (-8.004, 1.037, (1.614, 25.6)),
    (2.593, 0.725, None),  # 5
    (-3.544, 1.3, (1.614, 25.6)),
    (-6.392, 0.35, None),
    (0.0, 0.33, (1.517, 64.2)),
    (0.0, 0.703, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-0.73563, 2.0445e-02, 2.4312e-02, -3.5708e-02, 3.1671e-02, -1.013e-02, 0.0),
    3: (-1.0, 1.5704e-03, -2.2178e-03, -4.8991e-03, 1.9608e-02, -9.8385e-03, 0.0),
    4: (17.955, 8.6684e-04, 4.8988e-03, 4.2656e-03, 1.3008e-02, -8.7395e-03, 0.0),
    5: (-90.0, 5.9505e-01, -2.0156e+00, 5.8199e+00, -9.8298e+00, 9.0228e+00, -3.1899e+00),
    6: (7.2023, -8.732e-02, -7.9348e-02, 1.5107e-01, -2.0901e-01, 1.9939e-02, 1.0485e-01),
    7: (5.8818, -3.202e-02, -2.5416e-02, 3.1734e-02, -2.0674e-02, 6.4297e-03, -7.6245e-04),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6}  # number: front surface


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
