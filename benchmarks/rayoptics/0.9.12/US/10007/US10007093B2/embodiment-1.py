"""US10007093B2/embodiment-1: miniature camera lens, 6 elements, 9.44 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 9.44 / 2.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (13.683, 1.171, (1.544, 55.9)),  # 1
    (76.158, 1.218, None),
    (0.0, 0.046, None),  # 3: stop
    (9.578, 0.5, (1.66, 20.4)),
    (4.746, 0.132, None),  # 5
    (7.526, 1.86, (1.544, 55.9)),
    (-7.094, 0.742, None),
    (-10.801, 0.784, (1.544, 55.9)),
    (-5.265, 0.1, None),
    (13.959, 0.885, (1.544, 55.9)),  # 10
    (10.916, 3.187, None),
    (-3.274, 1.0, (1.544, 55.9)),
    (-47.649, 1.269, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-3.1183, 2.8409e-04, 1.0221e-04, 2.1709e-06, -6.5548e-08),
    2: (1.0, 1.3347e-03, 1.6206e-04, 4.6949e-06, -1.0569e-06),
    4: (11.342, -1.4997e-02, 1.3769e-03, -4.3312e-04, 2.7077e-05),
    5: (-10.601, -5.0031e-03, 9.2176e-04, -2.1303e-04, 1.6952e-05),
    6: (-28.114, 1.537e-03, -2.3067e-04, 1.0385e-05, -4.0049e-06),
    7: (-5.5762, -1.1534e-02, -2.7081e-04, 3.9516e-05, -1.6379e-06),
    8: (10.565, -3.8076e-03, -1.2601e-03, 2.7059e-05, 1.0089e-05),
    9: (-0.5032, -1.049e-03, -5.0131e-04, -6.483e-05, 5.0832e-06),
    10: (-50.0, -9.086e-03, 5.6779e-04, -8.0804e-05, 6.104e-07),
    11: (-1.0, -9.6714e-03, 6.0596e-04, -5.1502e-05, 1.3937e-06),
    12: (-0.2033, -2.6125e-03, -1.501e-04, 1.0041e-05, -4.8221e-07),
    13: (-1.0, -2.4677e-03, 1.7995e-05, 2.8982e-07, -1.6015e-11),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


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
