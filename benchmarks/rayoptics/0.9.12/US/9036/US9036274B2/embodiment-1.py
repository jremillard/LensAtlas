"""US9036274B2/embodiment-1: miniature camera lens, 5 elements, 2.18 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 2.18 / 2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.609, 0.34, (1.544, 55.9)),  # 1
    (4.912, 0.013, None),
    (0.0, 0.164, None),  # 3: stop
    (1.457, 0.25, (1.64, 23.3)),
    (1.055, 0.162, None),  # 5
    (8.802, 0.616, (1.544, 55.9)),
    (-0.76, 0.126, None),
    (-0.439, 0.257, (1.64, 23.3)),
    (-0.675, 0.094, None),
    (0.83, 0.379, (1.544, 55.9)),  # 10
    (0.642, 0.5, None),
    (0.0, 0.2, (1.517, 64.2)),
    (0.0, 0.245, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-1.2875, -5.4269e-02, 3.0281e-01, -1.9318e+00, 4.7118e+00, -6.0687e+00, 8.552e-02, 0.0),
    2: (-20.0, -5.6424e-01, 7.1024e-01, 3.2871e-03, -5.1675e+00, 6.6674e+00, -1.2288e-01, 0.0),
    4: (-12.559, -7.4566e-01, -4.2478e-01, 2.5973e+00, -5.2031e+00, 9.2935e-01, 7.8495e-02, 0.0),
    5: (-3.2004, -7.4379e-01, 2.0183e-01, 8.0073e-01, -1.1447e+00, -2.3008e+00, 1.0604e+00, 0.0),
    6: (2.986, -1.6656e-01, -2.0992e-01, -8.8117e-01, 1.9848e+00, 2.8112e+00, -7.9038e+00, -1.818e+00),
    7: (-0.59868, 5.4469e-02, 1.4914e-01, -4.1067e-01, -7.4268e-02, 1.9487e+00, -1.7428e+00, 0.0),
    8: (-2.3557, -2.2674e-01, -1.2666e-01, 1.0797e+00, -2.0186e+00, 7.0654e-01, 2.0299e+00, -1.129e+00),
    9: (-0.86486, 5.8943e-01, -6.2547e-01, 2.8591e-01, 2.2271e-01, -1.8452e-01, -1.0034e-01, 2.3705e-01),
    10: (-6.0725, -2.9264e-01, -3.4205e-03, -2.6242e-04, 4.5147e-02, -8.6502e-03, 3.8728e-03, 0.0),
    11: (-3.7544, -2.164e-01, 6.8169e-02, -2.4778e-02, 9.3929e-03, -5.6e-03, 2.2867e-03, -1.4254e-03),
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
