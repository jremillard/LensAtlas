"""US9798105B2/embodiment-8: wide-angle lens, 4 elements, 1.48 mm, f/2.45. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.48 / 2.45

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-3.582, 1.49, (1.544, 56)),  # 1
    (3.16, 1.527, None),
    (5.714, 1.65, (1.66, 20.4)),
    (4.528, 0.194, None),
    (0.0, 0.051, None),  # 5: stop
    (1.55, 1.43, (1.544, 56)),
    (-0.958, 0.136, None),
    (-8.122, 0.66, (1.634, 23.8)),
    (1.619, 0.2, None),
    (0.0, 0.42, (1.517, 64.2)),  # 10
    (0.0, 0.2, None),
    (0.0, 0.6, (1.517, 64.2)),
    (0.0, 0.531, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-17.615, 7.1822e-03, -4.019e-04, 1.1968e-05, -1.701e-07),
    2: (-17.761, 1.1749e-01, -3.3939e-02, 1.3192e-02, 0.0),
    3: (6.0782, -4.2216e-02, 8.4955e-03, -3.6409e-03, 3.8131e-04),
    4: (33.633, -1.8851e-01, 7.235e-02, 9.32e-02, -3.8437e-01),
    6: (-4.756, -4.5065e-02, 3.0156e-02, -1.3613e-01, 0.0),
    7: (-1.4703, 6.0007e-02, -1.377e-01, 4.5753e-02, -2.4734e-02),
    8: (50.0, -1.6626e-01, 1.944e-01, -3.4025e-01, 1.844e-01),
    9: (-11.659, -7.1539e-02, 4.9359e-02, -3.5029e-02, 1.1451e-02),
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
