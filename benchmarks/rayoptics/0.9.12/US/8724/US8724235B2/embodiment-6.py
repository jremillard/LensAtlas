"""US8724235B2/embodiment-6: miniature camera lens, 3 elements, 2.04 mm, f/2.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 2.04 / 2.6

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.81941, 0.455, (1.544, 55.9)),  # 1
    (-1.53376, -0.039, None),
    (0.0, 0.465, None),  # 3: stop
    (-0.50815, 0.241, (1.64, 23.3)),
    (-0.64238, 0.122, None),  # 5
    (2.10841, 0.606, (1.535, 56.3)),
    (1.32582, 0.3, None),
    (0.0, 0.2, (1.517, 64.2)),
    (0.0, 0.304, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-30.8097, 1.69734e-01, -2.56392e+00, 2.54285e+00, -4.56298e+00, 5.85569e+00, -3.67347e+01, -2.02295e+01),
    2: (-4.98671, -7.40562e-01, 4.29937e-01, -2.74306e+00, 6.58429e+00, -4.32259e-03, -1.46288e-02, -1.29761e-02),
    4: (-3.83132, -1.51363e+00, 6.73914e+00, 3.32041e+01, -1.8496e+02, 2.33924e+02, -4.52759e-03, -7.38576e-02),
    5: (-1.85069, -3.39189e-02, 4.69625e-01, 1.20239e+01, 2.12351e+01, -1.7493e+02, 2.30016e+02, -6.16864e+01),
    6: (-20.0, -8.19814e-01, 1.15616e+00, -1.01751e+00, 3.18107e-01, -5.74732e-02, -2.21336e-01, 5.41266e-01),
    7: (-7.45959, -4.35028e-01, 4.15074e-01, -3.24821e-01, 7.1639e-02, 2.57011e-02, 3.01274e-03, -1.4729e-02),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6}  # number: front surface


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
