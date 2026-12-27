"""US8717687B2/embodiment-8: miniature camera lens, 5 elements, 2.98 mm, f/1.85. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 2.98 / 1.85

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.0, None),  # 1: stop
    (1.68871, 0.455, (1.544, 55.9)),
    (3.5045, 0.235, None),
    (2.90221, 0.25, (1.64, 23.3)),
    (1.47602, 0.107, None),  # 5
    (1.86285, 0.458, (1.544, 55.9)),
    (5.4223, 0.1, None),
    (0.0, 0.208, None),
    (-100.0, 0.59, (1.544, 55.9)),
    (-0.63606, 0.108, None),  # 10
    (-5.7183, 0.3, (1.544, 55.9)),
    (0.70571, 0.6, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.466, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.559907, -4.44885e-02, 1.60396e-01, -5.55924e-01, 6.68507e-01, -8.34414e-02, -4.06262e-01, 8.3605e-04),
    3: (2.15122, -1.33603e-01, -6.24083e-02, 1.37157e-01, -7.5545e-01, 7.66066e-01, -2.75276e-01, -8.59993e-02),
    4: (-34.9714, -3.56266e-01, 2.30232e-02, -4.36882e-01, 6.55596e-01, -1.41765e+00, 1.21633e+00, 4.48387e-03),
    5: (-9.4019, -2.1945e-01, 1.50838e-01, -3.34141e-01, 2.20604e-01, -2.30381e-02, -6.08169e-02, 4.32596e-02),
    6: (-18.4086, 1.2644e-01, -1.09213e-01, 9.56915e-02, -7.01806e-02, -1.24315e-02, 4.5258e-02, -3.53355e-02),
    7: (19.6492, -1.94658e-01, 4.04907e-01, -6.83638e-01, 5.40279e-01, -2.98941e-02, -2.2037e-01, 8.54483e-02),
    9: (-50.0, -2.41034e-01, 5.59103e-01, -5.42483e-01, 2.24906e-01, -2.36051e-02, -7.14655e-03, -1.46717e-03),
    10: (-3.84806, -1.70728e-01, 2.67588e-01, -2.43507e-02, -4.02488e-02, 7.79663e-03, 5.06528e-04, -1.24467e-04),
    11: (-87.9617, -5.21957e-03, -8.0749e-02, 4.99541e-02, -1.23464e-02, 3.99924e-03, -1.13683e-03, 7.66664e-05),
    12: (-6.65457, -9.82244e-02, 3.71475e-02, -1.32978e-02, 2.81555e-03, -3.3128e-04, 1.24456e-05, 0.0),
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
