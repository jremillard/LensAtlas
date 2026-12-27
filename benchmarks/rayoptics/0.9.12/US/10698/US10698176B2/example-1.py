"""US10698176B2/example-1: wide-angle lens, 4 elements, 3.43 mm, f/2.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 4
EPD = 3.43 / 2.4

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (30.0, 0.5, (1.5346, 56.1)),  # 1
    (2.008, 1.154, None),
    (-19.627, 1.816, (1.5346, 56.1)),
    (-4.459, -0.132, None),  # 4: stop
    (0.0, 1.552, None),  # 5
    (2.968, 1.859, (1.5346, 56.1)),
    (-2.081, 0.081, None),
    (-3.11, 0.397, (1.6503, 21.5)),
    (65.466, 0.6, None),
    (0.0, 0.21, (1.5168, 64.2)),  # 10
    (0.0, 3.915, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, -2.603e-02, -8.159e-03, 1.557e-03, -4.678e-04),
    4: (-4.387, -3.696e-02, 4.489e-03, -9.314e-04, 1.125e-04),
    6: (0.0, -1.596e-02, 2.626e-03, -2.849e-04, 4.258e-05),
    7: (-0.1568, 6.939e-03, 1.374e-02, -3.804e-03, 4.79e-04),
    8: (0.0, -3.116e-02, 2.349e-02, -6.777e-03, 6.236e-04),
    9: (0.0, -1.861e-02, 8.021e-03, -2.004e-03, 1.796e-04),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8}  # number: front surface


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
