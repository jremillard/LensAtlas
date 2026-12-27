"""US8670189B2/embodiment-7: miniature camera lens, 4 elements, 2.18 mm, f/2.46. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 2.18 / 2.46

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.061, None),  # 1: stop
    (1.19987, 0.395, (1.544, 55.9)),
    (-11.8889, 0.2, None),
    (-2.65335, 0.25, (1.634, 23.8)),
    (9.9073, 0.206, None),  # 5
    (-2.41605, 0.564, (1.544, 55.9)),
    (-0.43631, 0.052, None),
    (-99.9998, 0.315, (1.544, 55.9)),
    (0.5008, 0.3, None),
    (0.0, 0.3, (1.516, 64.1)),  # 10
    (0.0, 0.401, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.393417, -2.8216e-02, -7.04027e-01, 3.8218e+00, -1.49109e+01, -2.51566e+00, -3.04066e-02, 0.0),
    3: (-4.09287, -2.96863e-01, -1.31761e+00, 1.46662e+00, -5.02991e+00, -3.54547e-01, -8.49596e+00, 0.0),
    4: (-5.30108, -4.03215e-01, -2.39171e+00, 2.65407e+00, 4.92089e+00, -1.36228e+00, 0.0, 0.0),
    5: (-1.0, 1.23939e-01, -7.08558e-01, -1.06139e+00, 5.68839e+00, -3.78851e+00, 0.0, 0.0),
    6: (2.48276, 1.37479e-01, 4.13538e-01, 2.09736e+00, -1.37248e+01, 2.60175e+01, -1.5666e+01, -1.46605e+00),
    7: (-3.35855, -6.25589e-01, 1.27189e+00, -9.89974e-01, 7.83736e-01, 1.45599e+00, -1.272e+00, -7.22381e-01),
    8: (-1.0, -1.59791e-01, -5.70436e-02, 2.99312e-01, -1.58391e-01, -7.15635e-03, 2.22177e-02, -3.58926e-03),
    9: (-6.56596, -3.10577e-01, 3.29111e-01, -3.26627e-01, 2.24707e-01, -9.4151e-02, 1.9952e-02, -1.2794e-03),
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
