"""US8462449B2/embodiment-2: miniature camera lens, 3 elements, 4.35 mm, f/2.85. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 4.35 / 2.85

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.123, None),  # 1: stop
    (1.88319, 0.678, (1.517, 64.2)),
    (-45.0489, 0.727, None),
    (-0.53947, 0.295, (1.634, 23.8)),
    (-0.85014, 0.067, None),  # 5
    (2.97481, 1.8, (1.535, 56.3)),
    (-9.533, 0.9, None),
    (0.0, 0.7, (1.517, 64.2)),
    (0.0, 0.904, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-10.1405, 1.55686e-01, -1.92088e-01, 1.11426e-01, -1.265e-01, 2.88333e-02),
    3: (0.0, -8.55294e-02, -2.12825e-01, 2.11752e-01, -1.47332e-01, 0.0),
    4: (-1.20993, 8.76213e-02, -5.54582e-02, 4.01494e-01, -8.56068e-02, -1.90863e-01),
    5: (-1.37508, -4.83843e-02, 3.14696e-01, -7.57069e-02, 3.98389e-02, -3.69277e-02),
    6: (-46.579, -1.40148e-02, 5.04555e-03, -1.40177e-03, 3.15619e-04, -3.35871e-05),
    7: (-1.0, -1.40928e-02, 3.95746e-04, 9.70806e-05, -4.1995e-05, 2.04656e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6}  # number: front surface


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
