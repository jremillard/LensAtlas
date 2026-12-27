"""US10802251B2/embodiment-3: miniature camera lens, 5 elements, 9.71 mm, f/2.85. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 9.71 / 2.85

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (3.221, 1.648, (1.545, 56)),  # 1
    (-3.525, -0.29, None),
    (0.0, 0.395, None),  # 3: stop
    (-2.422, 1.304, (1.582, 30.2)),
    (-23.497, 0.178, None),  # 5
    (7.025, 1.22, (1.65, 21.5)),
    (18.785, 0.272, None),
    (-5.578, 0.601, (1.639, 23.5)),
    (-12.09, 0.443, None),
    (-12.634, 0.619, (1.559, 40.4)),  # 10
    (13.493, 1.5, None),
    (0.0, 0.3, (1.517, 64.2)),
    (0.0, 1.682, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.1965, -2.9302e-03, -1.811e-03, 8.22e-04, -5.2381e-04, 1.1515e-04, -1.248e-05, 0.0),
    2: (-1.9743, 2.1169e-02, -9.3091e-03, 2.6509e-03, -1.2849e-03, 4.5374e-04, -6.2452e-05, 0.0),
    4: (-2.0928, 5.6333e-02, -2.4195e-02, 8.2011e-03, -2.4106e-03, 6.2247e-04, -7.9879e-05, 0.0),
    5: (-14.55, 5.8327e-02, -5.7175e-02, 2.6372e-02, -5.0679e-03, -3.7894e-04, 1.8863e-04, 0.0),
    6: (7.5337, 1.277e-02, -5.7611e-02, 3.8114e-02, -1.2187e-02, 1.5618e-03, -2.5143e-05, 0.0),
    7: (-4.4314, -2.2787e-02, -1.037e-01, 1.6901e-01, -1.0814e-01, 3.0253e-02, -2.9832e-03, 0.0),
    8: (-3.2468, -5.7539e-03, -1.5889e-01, 3.2453e-01, -2.5139e-01, 8.3758e-02, -9.9949e-03, -2.6125e-05),
    9: (49.993, 5.0354e-03, -1.0032e-01, 2.4584e-01, -2.1782e-01, 9.1192e-02, -1.869e-02, 1.5911e-03),
    10: (-27.703, -8.5672e-02, -6.3909e-02, 1.6228e-01, -1.3515e-01, 5.484e-02, -1.1581e-02, 1.1057e-03),
    11: (47.913, -6.7363e-02, 2.2779e-03, 2.5165e-02, -2.2088e-02, 8.7131e-03, -1.6725e-03, 1.2538e-04),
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
