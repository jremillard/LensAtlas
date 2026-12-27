"""US9995908B2/embodiment-7: miniature camera lens, 4 elements, 3.26 mm, f/2.05. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 3.26 / 2.05

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.193, None),  # 1: stop
    (1.552, 0.715, (1.534, 55.9)),
    (12.07, 0.387, None),
    (-2.701, 0.267, (1.671, 19.5)),
    (12.5, 0.157, None),  # 5
    (2.746, 0.58, (1.559, 40.4)),
    (-3.051, 0.451, None),
    (1.992, 0.522, (1.559, 40.4)),
    (1.031, 0.5, None),
    (0.0, 0.21, (1.517, 64.2)),  # 10
    (0.0, 0.335, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-1.119, -1.673e-02, 3.4265e-01, -1.4889e+00, 3.0139e+00, -3.0526e+00, 1.158e+00, 0.0),
    3: (78.171, -1.6043e-01, 3.0868e-01, -1.3541e+00, 2.2493e+00, -1.8168e+00, 5.6804e-01, 0.0),
    4: (-54.957, -8.2975e-01, 1.5447e+00, -3.1442e+00, 5.3245e+00, -4.4749e+00, 1.3985e+00, 0.0),
    5: (-80.066, -5.2625e-01, 3.6393e-01, 5.8995e-01, -1.4801e+00, 1.6268e+00, -6.4645e-01, 0.0),
    6: (-4.4646, -7.2762e-02, -2.5761e-01, 5.9281e-01, -5.9373e-01, 3.1733e-01, -8.8854e-02, 1.0331e-02),
    7: (-2.5232, 1.5242e-01, -3.6839e-01, 4.5389e-01, -2.9315e-01, 1.0537e-01, -2.026e-02, 1.6129e-03),
    8: (-0.92428, -3.5343e-01, 1.77e-02, 1.0725e-01, -5.6182e-02, 1.2915e-02, -1.4538e-03, 6.498e-05),
    9: (-3.5709, -1.8758e-01, 7.9818e-02, -2.1894e-02, 2.7839e-03, 1.1703e-04, -6.2692e-05, 4.1177e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8}  # number: front surface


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
