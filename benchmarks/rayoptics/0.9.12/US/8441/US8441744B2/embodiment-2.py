"""US8441744B2/embodiment-2: miniature camera lens, 4 elements, 4.04 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 4.04 / 2.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.1, None),  # 1: stop
    (1.83973, 0.729, (1.544, 55.9)),
    (25.9271, 0.072, None),
    (-11.9903, 0.3, (1.544, 55.9)),
    (-3.6774, 0.48, None),  # 5
    (-0.88637, 0.481, (1.632, 23.4)),
    (-1.66984, 0.238, None),
    (2.11091, 1.287, (1.544, 55.9)),
    (2.77553, 0.7, None),
    (0.0, 0.3, (1.516, 64.1)),  # 10
    (0.0, 0.522, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-1.40603, -2.21683e-02, -3.33997e-02, 1.29747e-01, -4.33012e-01, 1.95142e-01, 1.43656e-01, -3.27123e-01),
    3: (-1.0, -4.60563e-01, -5.48635e-02, 5.26833e-01, -3.28534e-01, -1.98363e-01, -9.44624e-02, 1.96836e-01),
    4: (-1.0, -5.10091e-01, 1.33065e-01, 6.24645e-01, -2.98719e-01, -1.80202e-01, -5.28628e-01, 5.97867e-01),
    5: (9.78068, -1.00923e-01, 1.12764e-01, 1.45161e-01, -3.7837e-01, 4.08465e-01, 1.55717e-02, -2.09382e-01),
    6: (-4.87651, -5.83504e-01, 6.21168e-01, -5.37298e-01, 3.21303e-01, 1.30534e-01, 1.71722e-01, -3.40271e-01),
    7: (-0.392866, -1.29127e-01, 1.58917e-01, -1.1061e-01, 1.30544e-01, -2.3729e-03, -4.16965e-02, 1.19048e-02),
    8: (-15.9594, -1.24251e-01, 4.14966e-02, -1.08542e-02, 1.57951e-03, 3.00008e-04, -9.97356e-05, 6.35721e-06),
    9: (-1.59053, -8.55988e-02, 2.02452e-02, -4.10423e-03, 4.13079e-04, -1.05699e-05, -3.83272e-07, -1.92842e-07),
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
