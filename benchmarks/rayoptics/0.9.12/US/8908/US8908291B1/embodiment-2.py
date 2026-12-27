"""US8908291B1/embodiment-2: wide-angle lens, 4 elements, 2.2 mm, f/2.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 2.2 / 2.5

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.04, None),  # 1: stop
    (1.82, 0.46, (1.544, 56)),
    (-5.71, 0.2, None),
    (-14.68, 0.25, (1.642, 22)),
    (3.44, 0.19, None),  # 5
    (-2.56, 0.62, (1.544, 56)),
    (-0.62, 0.14, None),
    (1.03, 0.25, (1.544, 56)),
    (0.45, 0.39, None),
    (0.0, 0.21, (1.517, 64)),  # 10
    (0.0, 0.5, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-18.5989, 2.501e-01, -1.3873e+00, 2.139e+00, 5.771e+00, -7.46549e+01, 1.607376e+02),
    3: (69.62838, -5.407e-01, 1.642e-01, -1.2215e+00, 4.835e-01, 1.26344e+01, -1.67486e+01),
    4: (94.17092, -9.99e-01, 1.1533e+00, -7.348e+00, 3.27357e+01, -4.2812e+01, 1.34077e+01),
    5: (-100.0, -2.466e-01, 3.45e-02, 7.284e-01, -1.3466e+00, 2.3236e+00, -1.5321e+00),
    6: (0.4093, 4.5e-03, 3.576e-01, -4.797e-01, -6.88e-02, 3.859e-01, -1.639e-01),
    7: (-1.857, 8.23e-02, -3.626e-01, 3.08e-01, 5.311e-01, -6.83e-01, 2.257e-01),
    8: (-18.881, -1.255e-01, -1.81e-02, 4.27e-02, -8.1e-03, -1.3e-03, 3e-04),
    9: (-4.0749, -1.772e-01, 1.039e-01, -4.69e-02, 1.08e-02, -7e-04, -1e-04),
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
