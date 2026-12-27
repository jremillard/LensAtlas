"""US9103962B2/embodiment-2: wide-angle lens, 6 elements, 2.95 mm, f/2.08. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 2.95 / 2.08

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (68.943, 0.937, (1.535, 56.3)),  # 1
    (3.0, 2.755, None),
    (-1.454, 0.567, (1.535, 56.3)),
    (-2.35, 0.208, None),
    (3.093, 1.964, (1.535, 56.3)),  # 5
    (-5.208, -0.104, None),
    (0.0, 0.204, None),  # 7: stop
    (10.801, 2.89, (1.62, 60.3)),
    (-3.004, 0.196, None),
    (-2.041, 0.752, (1.634, 23.8)),  # 10
    (24.18, 0.1, None),
    (3.251, 1.182, (1.535, 56.3)),
    (-40.399, 0.3, None),
    (0.0, 0.3, (1.517, 64.2)),
    (0.0, 0.1, None),  # 15
    (0.0, 0.4, (1.517, 64.2)),
    (0.0, 1.646, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-13.114, 2.587e-02, -4.5013e-03, 5.9642e-04, -6.091e-05, 4.1847e-06, -1.6236e-07, 2.6386e-09),
    2: (0.020594, 3.7658e-02, 2.7157e-03, -3.559e-03, 1.2167e-03, -2.7197e-04, 3.0544e-05, -1.2928e-06),
    3: (-3.6942, 1.3446e-02, -2.7653e-02, 2.0158e-02, -7.5893e-03, 1.6864e-03, -2.0695e-04, 1.0595e-05),
    4: (-18.191, -1.8305e-02, 2.7452e-02, -2.8489e-02, 2.2812e-02, -9.9564e-03, 2.2767e-03, -2.1022e-04),
    5: (-0.014513, 3.5552e-02, -7.4746e-02, 7.1933e-02, -4.0021e-02, 1.3302e-02, -2.407e-03, 1.8229e-04),
    6: (-39.893, -2.6587e-02, 2.2136e-03, 1.0961e-02, -9.2717e-03, 3.6474e-03, -6.3834e-04, 3.9974e-05),
    10: (-5.4761, -1.6863e-02, -1.86e-02, 1.9876e-02, -1.1194e-02, 3.7546e-03, -6.9102e-04, 5.4012e-05),
    11: (-59.294, 2.7962e-02, -2.0594e-02, 1.0518e-02, -2.6184e-03, 3.2358e-04, -1.7577e-05, 3.0317e-07),
    12: (-12.527, -7.183e-03, 6.1848e-03, -6.7753e-03, 3.8922e-03, -1.0588e-03, 1.4109e-04, -7.5584e-06),
    13: (-0.84574, -2.072e-02, 1.1163e-02, -5.8704e-03, 1.9576e-03, -3.761e-04, 4.2128e-05, -2.1828e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10, 6: 12}  # number: front surface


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
