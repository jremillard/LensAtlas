"""US10768394B2/embodiment-10: miniature camera lens, 4 elements, 1.83 mm, f/2.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
OBJECT_DISTANCE = 400.0
STOP = 1
EPD = 1.83 / 2.5

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.082, None),  # 1: stop
    (-0.796, 0.239, (1.536, 56.1)),
    (-0.902, 0.036, None),
    (-21.848, 0.553, (1.535, 56)),
    (-70.337, 0.44, None),  # 5
    (1.99, 1.161, (1.535, 56)),
    (-0.824, 0.429, None),
    (-0.466, 0.706, (1.641, 19.5)),
    (-0.75, 0.937, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-2.0596, 7.5305e-01, -1.521e+00, 3.0399e+00, -8.6984e-01, 0.0, 0.0, 0.0),
    3: (0.43075, 1.0058e+00, 1.927e-01, -5.7916e+00, 2.2768e+01, 1.3024e+01, 4.9403e+00, 0.0),
    4: (99.0, -6.3512e-01, 6.4212e-01, -4.1628e+00, 4.8426e+00, 0.0, 0.0, 0.0),
    5: (99.0, -9.7949e-01, 1.4516e+00, -4.0285e+00, 7.9359e+00, -9.5981e+00, 0.0, 0.0),
    6: (-2.8915, -3.1786e-01, 2.6786e-02, -6.7924e-02, -4.7259e-01, 7.8124e-01, -2.8424e-01, 0.0),
    7: (-0.90835, 3.2093e-01, -5.4348e-01, 4.5296e-01, -2.178e-01, 2.6593e-02, 1.5174e-02, 0.0),
    8: (-2.1659, -3.2352e-02, -1.7156e-01, 3.5531e-01, -2.3322e-01, 7.0004e-02, -8.2173e-03, 0.0),
    9: (-2.1405, 2.3604e-02, -8.0987e-02, 6.3378e-02, -1.351e-02, -7.2503e-03, 4.4047e-03, -6.5667e-04),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8}  # number: front surface


def build(table, epd, distance=1e10, first=1):
    """Surfaces of the lens from number `first` on."""
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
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


lens = build(ROWS, EPD, distance=OBJECT_DISTANCE)
out = {"f": first_order(lens).efl}
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = first_order(build(pair, 0.1, first=front)).efl
print(json.dumps(out))
