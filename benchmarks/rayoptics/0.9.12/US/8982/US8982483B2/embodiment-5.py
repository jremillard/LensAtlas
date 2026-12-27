"""US8982483B2/embodiment-5: miniature camera lens, 4 elements, 3.88 mm, f/2.57. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 3.88 / 2.57

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.165, None),  # 1: stop
    (1.65733, 0.599, (1.544, 55.9)),
    (11.5599, 0.321, None),
    (-2.07423, 0.711, (1.634, 23.8)),
    (-6.9572, 0.161, None),  # 5
    (5.848, 0.85, (1.544, 55.9)),
    (-1.76979, 0.942, None),
    (-0.57111, 0.544, (1.634, 23.8)),
    (-0.87551, 0.4, None),
    (0.0, 0.2, (1.516, 64.1)),  # 10
    (0.0, 0.448, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-0.400865, 2.31089e-02, -4.24326e-03, 4.21379e-02, -7.81835e-02, 1.59521e-03),
    3: (11.8667, -2.71596e-02, -1.14517e-01, 9.40399e-02, -2.41208e-01, -1.41753e-03),
    4: (1.76855, -9.46983e-02, 8.37322e-03, -1.38986e-01, -3.40376e-03, -5.19516e-04),
    5: (27.1049, -1.28146e-01, 7.35707e-02, -1.11766e-02, -1.76765e-02, 2.66738e-02),
    6: (-20.0, -1.2752e-01, 2.84294e-02, -8.42387e-03, -1.06406e-02, 6.21214e-03),
    7: (-3.0095, -3.88382e-02, -3.05973e-02, 1.67456e-02, -6.99149e-03, 8.38334e-04),
    8: (-1.50876, -6.53471e-04, -1.71469e-02, -2.73866e-03, -1.3105e-03, 1.75436e-03),
    9: (-1.76701, 5.3622e-02, -1.9631e-02, 5.86162e-04, 4.35792e-04, -9.5271e-06),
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
