"""US9784945B1/embodiment-9: wide-angle lens, 4 elements, 2.67 mm, f/2.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 2.67 / 2.4

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (75.784, 0.361, (1.505, 56.5)),  # 1
    (2.687, 1.624, None),
    (0.0, -0.003, None),  # 3: stop
    (4.106, 0.88, (1.505, 56.5)),
    (-2.576, 0.891, None),  # 5
    (-14.522, 0.381, (1.631, 21.4)),
    (-3.473, 0.847, None),
    (2.88, 0.669, (1.619, 23.5)),
    (1.987, 0.515, None),
    (0.0, 0.515, (1.51, 64.2)),  # 10
    (0.0, 0.52, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (14.719, 1.7011e-01, -9.587e-02, 4.7431e-02, -1.5726e-02, 2.6518e-03, -1.7633e-04),
    2: (0.88049, 2.2489e-01, -4.1515e-02, -3.13e-02, 8.2942e-02, -4.617e-02, 6.1023e-03),
    4: (-35.473, 3.3659e-02, -5.936e-02, -3.733e-02, 1.2144e-01, -1.4767e-01, 3.6411e-02),
    5: (3.7296, 1.6977e-03, -1.782e-02, 1.8878e-02, -2.3758e-02, 1.3256e-02, -3.294e-03),
    6: (77.59, 2.1931e-03, -1.329e-02, -2.0045e-03, 3.8561e-03, -1.7587e-03, 3.0152e-04),
    7: (-1.0436, -8.1103e-03, 5.583e-03, -5.995e-03, 2.6738e-03, 5.5679e-04, -2.5467e-04),
    8: (-1.069, -9.4425e-02, 9.8673e-03, -1.2385e-02, 7.5539e-03, -1.5817e-03, 1.115e-04),
    9: (-0.4925, -7.5909e-02, 1.2564e-03, 2.9182e-03, -9.3643e-04, 1.2524e-04, -6.7578e-06),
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
