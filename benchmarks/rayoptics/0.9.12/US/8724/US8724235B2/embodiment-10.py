"""US8724235B2/embodiment-10: miniature camera lens, 3 elements, 1.88 mm, f/2.35. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 1.88 / 2.35

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.01, None),  # 1: stop
    (1.6437, 0.451, (1.542, 62.9)),
    (-1.58101, 0.355, None),
    (-0.45653, 0.282, (1.607, 26.6)),
    (-0.59069, 0.035, None),  # 5
    (1.70497, 0.626, (1.535, 56.3)),
    (1.30102, 0.3, None),
    (0.0, 0.2, (1.517, 64.2)),
    (0.0, 0.357, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-14.904, 2.34776e-02, -3.21835e+00, 1.33769e+01, -4.94593e+01, 5.81069e+00, -3.67585e+01, -2.03845e+01),
    3: (-1.61973, -8.21166e-01, -2.2311e-01, 5.36526e-02, 8.02117e+00, -2.35364e+01, -6.33723e+01, 5.20995e+01),
    4: (-2.55585, -1.53046e+00, 6.61879e+00, 3.24838e+01, -1.84441e+02, 2.49432e+02, 4.03618e+01, -1.92913e+02),
    5: (-1.79092, -8.55235e-02, 3.21317e-01, 1.19092e+01, 2.1711e+01, -1.74048e+02, 2.30777e+02, -6.56121e+01),
    6: (-2.85882, -6.91849e-01, 1.15966e+00, -9.66582e-01, 4.2911e-01, -7.75311e-03, -1.58559e-01, 6.22641e-02),
    7: (-3.94005, -4.48722e-01, 4.58025e-01, -2.95447e-01, 6.72158e-02, 1.79965e-02, -7.31724e-04, -6.03514e-03),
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
