"""US8988796B1/embodiment-5: miniature camera lens, 4 elements, 2.24 mm, f/2.51. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 2.24 / 2.51

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.367, 0.3, (2.144, 17.8)),  # 1
    (1.11, 0.144, None),
    (0.0, -0.015, None),  # 3: stop
    (3.909, 1.483, (1.525, 70.3)),
    (-0.932, 0.325, None),  # 5
    (-0.341, 0.277, (1.639, 23.5)),
    (-0.651, 0.03, None),
    (0.897, 0.606, (1.565, 57)),
    (3.302, 0.8, None),
    (0.0, 0.3, (1.517, 64.2)),  # 10
    (0.0, 0.342, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (1.1992, 5.8324e-02, -1.4402e-01, 1.0028e+00, -4.0021e+00, 8.9035e+00, -9.8479e+00, 3.0263e+00),
    2: (1.9195, 1.2422e-01, -5.2189e-01, 4.2713e+00, 1.8016e+01, -4.2193e+02, 2.2697e+03, -4.1004e+03),
    4: (21.734, -9.9032e-02, 5.9983e+00, -1.1966e+02, 1.4083e+03, -9.4428e+03, 3.3923e+04, -5.061e+04),
    5: (-0.72786, -1.2252e-01, 5.299e-01, -3.0301e+00, 7.9248e+00, -1.0795e+01, 6.3429e+00, -8.0066e-01),
    6: (-0.98774, 2.5606e+00, -7.974e+00, 1.4853e+01, -1.148e+01, -4.474e+00, 1.2594e+01, -5.416e+00),
    7: (-3.1767, -1.2881e-01, -6.617e-01, 1.1888e+00, -4.2607e-01, -5.172e-01, 5.0722e-01, -1.2485e-01),
    8: (-0.83817, -4.2259e-01, 4.3675e-01, -4.6275e-01, 3.138e-01, -1.2912e-01, 2.9275e-02, -2.8533e-03),
    9: (-24.331, 3.5717e-01, -4.5759e-01, 2.9937e-01, -1.1921e-01, 2.8364e-02, -3.7104e-03, 2.0238e-04),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8}  # number: front surface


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
