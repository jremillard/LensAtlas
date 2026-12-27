"""US9097877B2/embodiment-6: miniature camera lens, 5 elements, 2.67 mm, f/2.45. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 2.67 / 2.45

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.022, None),  # 1: stop
    (2.665, 0.381, (1.544, 55.9)),
    (-67.371, 0.191, None),
    (3.189, 0.394, (1.544, 55.9)),
    (-21.35, 0.168, None),  # 5
    (-1.103, 0.59, (1.544, 55.9)),
    (-0.855, 0.035, None),
    (-2.03, 0.3, (1.634, 23.8)),
    (7.595, 0.05, None),
    (1.093, 0.7, (1.583, 30.2)),  # 10
    (1.296, 0.7, None),
    (0.0, 0.2, (1.517, 64.2)),
    (0.0, 0.291, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-7.6094, -5.7199e-02, -2.0058e-01, -5.6842e-02, -5.7656e-01, 2.617e+00, -4.5231e+00, -3.063e+00),
    3: (1.0, -3.2711e-01, -1.1271e-01, -4.7366e-01, 1.8826e+00, -3.8974e+00, 2.6993e+00, 1.8005e+00),
    4: (1.7045, -2.3006e-01, -4.7523e-01, 2.7181e-02, -6.1544e-01, 1.2508e+00, -2.0966e+00, 2.6321e+00),
    5: (-50.0, 6.7552e-02, -4.5521e-01, -6.2381e-02, 5.7022e-02, 1.0799e-01, -1.0177e-01, -4.8071e-03),
    6: (-3.619, 5.5401e-02, -6.0861e-02, -1.5905e-01, 1.4997e-01, 9.7723e-02, 4.4465e-02, -9.2247e-02),
    7: (-0.65578, -1.6603e-01, 1.4735e-01, 1.813e-02, 9.4403e-03, 7.574e-04, -8.1571e-04, 4.3084e-02),
    8: (-1.0, -4.6917e-01, -6.8452e-02, 1.6297e-01, 8.7198e-02, 3.0288e-03, -2.122e-02, -6.715e-03),
    9: (-50.0, -4.3032e-01, 1.8765e-01, -6.7613e-04, 1.416e-02, 1.849e-04, -6.7951e-03, 1.3202e-03),
    10: (-6.4816, -1.5128e-02, -1.4621e-01, 1.1819e-01, -3.9362e-02, 4.3985e-03, 0.0, 0.0),
    11: (-1.2977, -1.4842e-01, 2.7402e-02, 2.41e-04, -1.1328e-03, 1.1229e-04, 0.0, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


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
