"""US9057868B1/embodiment-5: wide-angle lens, 5 elements, 2.81 mm, f/2.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 2.81 / 2.2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.09, None),  # 1: stop
    (2.1, 0.37, (1.544, 56.5)),
    (17.04, 0.26, None),
    (19.85, 0.23, (1.632, 23)),
    (2.36, 0.05, None),  # 5
    (3.35, 0.51, (1.533, 55.7)),
    (-4.71, 0.32, None),
    (-1.12, 0.52, (1.515, 57)),
    (-0.85, 0.03, None),
    (1.37, 0.65, (1.544, 56.5)),  # 10
    (0.8, 0.5, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.6, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-5.5534, 4.7608e-02, -1.2392e-01, 3.8764e-01, -1.8448e+00, 3.3318e+00, -2.5839e+00, 0.0),
    3: (-20.0, -1.045e-01, -8.8631e-02, -1.3688e-01, -2.5284e-01, 8.9725e-01, -1.0927e+00, 1.1739e-01),
    4: (13.326, -2.8628e-01, 1.8467e-01, -5.1955e-01, -1.2056e-01, 1.2696e+00, -1.001e+00, 6.5271e-02),
    5: (-15.972, -1.9525e-01, 3.3977e-01, -4.2505e-01, -6.4745e-03, 1.2486e-01, 2.9603e-01, -2.5678e-01),
    6: (-34.064, -1.1319e-01, 1.6679e-01, 1.035e-01, -4.6394e-01, 1.61391e-03, 5.4659e-01, -2.8293e-01),
    7: (1.7279, -1.1914e-01, 1.0076e-01, -3.0852e-01, 7.4249e-01, -4.9633e-01, -1.1763e-01, 1.4518e-01),
    8: (-6.7054, -2.7536e-01, -9.3345e-02, 3.4991e-01, 1.3595e-01, -1.7851e-01, -1.6991e-01, 1.181e-01),
    9: (-2.4763, -2.1468e-01, 6.1533e-03, 1.0066e-01, 2.7339e-02, -4.2783e-02, 8.5913e-03, 4.161e-04),
    10: (-0.83693, -3.6183e-01, 2.5142e-01, -1.2567e-01, 3.2047e-02, -3.1683e-03, 0.0, 0.0),
    11: (-3.7821, -8.9192e-02, 4.3928e-02, -1.4344e-02, 2.2769e-03, -1.4091e-04, 0.0, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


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
