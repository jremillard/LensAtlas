"""US9995908B2/embodiment-1: miniature camera lens, 4 elements, 3.3 mm, f/2.06. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 3.3 / 2.06

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.183, None),  # 1: stop
    (1.603, 0.707, (1.544, 55.9)),
    (18.783, 0.385, None),
    (-2.024, 0.341, (1.66, 20.4)),
    (-10.356, 0.061, None),  # 5
    (0.0, 0.15, None),
    (1.939, 0.459, (1.544, 55.9)),
    (0.0, 0.531, None),
    (1.51, 0.45, (1.535, 55.8)),
    (0.947, 0.5, None),  # 10
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.324, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-1.3672, -2.4943e-02, 3.8686e-01, -1.5985e+00, 3.0879e+00, -3.0551e+00, 1.1559e+00, 0.0),
    3: (45.221, -1.5127e-01, 2.5294e-01, -1.2711e+00, 2.2255e+00, -1.8188e+00, 5.6725e-01, 0.0),
    4: (-27.342, -8.0643e-01, 1.5819e+00, -3.1852e+00, 5.3358e+00, -4.4747e+00, 1.4006e+00, 0.0),
    5: (-67.635, -4.7233e-01, 3.4403e-01, 6.0527e-01, -1.5083e+00, 1.6395e+00, -6.4596e-01, 0.0),
    7: (-4.6766, -9.5238e-02, -2.6356e-01, 5.971e-01, -5.8762e-01, 3.14e-01, -9.0022e-02, 1.0952e-02),
    8: (0.0, 8.0427e-02, -3.6992e-01, 4.5983e-01, -2.9297e-01, 1.0514e-01, -2.0384e-02, 1.6476e-03),
    9: (-3.6958, -3.5254e-01, 2.2819e-02, 1.0726e-01, -5.6376e-02, 1.2923e-02, -1.4521e-03, 6.513e-05),
    10: (-3.4329, -2.2334e-01, 9.4139e-02, -2.3562e-02, 2.6692e-03, 1.4033e-04, -6.1356e-05, 3.9444e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 7, 4: 9}  # number: front surface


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
