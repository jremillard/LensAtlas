"""US9335511B2/embodiment-1: miniature camera lens, 5 elements, 4.12 mm, f/2.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 4.12 / 2.4

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.381, 0.63, (1.544, 56.1)),  # 1: stop
    (8.924, 0.09, None),
    (4.656, 0.3, (1.632, 23.4)),
    (1.988, 0.37, None),
    (-6.107, 0.37, (1.544, 56.1)),  # 5
    (-2.683, 0.42, None),
    (-1.294, 0.44, (1.635, 24)),
    (-1.591, 0.1, None),
    (2.674, 0.86, (1.544, 56.1)),
    (1.684, 0.18, None),  # 10
    (0.0, 0.3, (1.517, 64.2)),
    (0.0, 0.71, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-0.1857, 8.822e-03, 2.769e-02, -5.482e-02, 6.735e-02, -2.65e-03, -3.576e-02),
    2: (0.0, -1.533e-01, 3.258e-01, -4.407e-01, 3.643e-01, -1.995e-01, 0.0),
    3: (0.0, -2.557e-01, 4.932e-01, -5.532e-01, 3.437e-01, -1.596e-01, 0.0),
    4: (3.39, -1.678e-01, 2.501e-01, -1.168e-01, -1.009e-01, 7.702e-02, 0.0),
    5: (0.0, -1.242e-01, 3.027e-02, 5.238e-02, 1.532e-01, -1.558e-01, -3.302e-02),
    6: (0.0, -4.577e-02, -2.435e-02, 9.005e-02, 8.243e-02, -1.06e-01, 1.767e-02),
    7: (-7.75, -1.172e-01, 2.44e-02, 3.182e-02, 1.992e-02, -4.579e-02, 1.49e-02),
    8: (-7.074, -1.305e-01, 6.054e-02, 5.414e-03, -6.086e-03, -1.476e-03, 6.415e-04),
    9: (-17.56, -1.81e-01, 8.834e-02, -1.984e-02, 2.252e-03, -1.045e-04, 0.0),
    10: (-8.176, -6.832e-02, 1.848e-02, -3.813e-03, 4.408e-04, -1.997e-05, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 7, 5: 9}  # number: front surface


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
# From surface 10, the last one with power.
out["bf"] = first_order(lens).bfl + sum(thickness for _, thickness, _ in ROWS[9:-1])
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = first_order(build(pair, 0.1, first=front)).efl
print(json.dumps(out))
