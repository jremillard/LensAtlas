"""US10948690B2/embodiment-2: miniature camera lens, 5 elements, 6.24 mm, f/2.45. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 6.24 / 2.45

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.503, None),  # 1: stop
    (1.692, 0.923, (1.534, 55.9)),
    (-2.614, 0.069, None),
    (-2.058, 0.529, (1.683, 18.6)),
    (-2.2, 0.051, None),  # 5
    (-3.324, 0.224, (1.56, 40)),
    (2.17, 0.19, None),
    (0.0, 0.154, None),
    (3.304, 0.263, (1.552, 49)),
    (3.756, 1.712, None),  # 10
    (-6.921, 0.581, (1.544, 56)),
    (31.055, 0.5, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.407, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.30251, -1.0791e-04, 1.8478e-02, -5.0027e-02, 7.0378e-02, -5.9201e-02, 2.6416e-02, -5.2784e-03, 0.0, 0.0),
    3: (-12.975, 1.9213e-01, -4.1944e-01, 6.5314e-01, -6.6832e-01, 4.2679e-01, -1.5425e-01, 2.3426e-02, 0.0, 0.0),
    4: (-2.6068, 3.173e-01, -6.4205e-01, 1.049e+00, -1.1291e+00, 7.5349e-01, -2.7881e-01, 4.3198e-02, 0.0, 0.0),
    5: (1.7207, 4.6131e-01, -9.8814e-01, 2.239e+00, -3.2768e+00, 2.8568e+00, -1.3002e+00, 2.3369e-01, 0.0, 0.0),
    6: (5.9803, 2.7503e-01, -4.3171e-01, 1.3773e+00, -2.6416e+00, 2.8404e+00, -1.5205e+00, 3.2752e-01, 0.0, 0.0),
    7: (-18.158, -1.0048e-01, 5.5221e-01, -1.0497e+00, 8.1317e-01, 3.2721e-01, -1.0381e+00, 5.7613e-01, 0.0, 0.0),
    9: (-79.206, -1.1502e-01, -5.8954e-01, 1.7186e+00, -3.2046e+00, 3.3637e+00, -1.833e+00, 4.0394e-01, 0.0, 0.0),
    10: (-42.907, -1.2659e-01, -2.205e-02, 1.0338e-01, -5.5349e-02, -4.8929e-02, 1.2638e-01, -5.8884e-02, 0.0, 0.0),
    11: (-90.0, -1.552e-01, 1.2573e-01, -1.3569e-01, 1.0625e-01, -5.5363e-02, 1.8347e-02, -3.5211e-03, 3.3752e-04, 1.1176e-05),
    12: (90.0, -1.4015e-01, 1.1503e-01, -1.1589e-01, 8.2306e-02, -3.9509e-02, 1.2503e-02, -2.4961e-03, 2.8442e-04, -1.401e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 9, 5: 11}  # number: front surface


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
