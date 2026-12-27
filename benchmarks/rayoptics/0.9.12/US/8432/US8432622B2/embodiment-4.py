"""US8432622B2/embodiment-4: miniature camera lens, 4 elements, 2.76 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 2.76 / 2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.84075, 0.6, (1.53, 55.8)),  # 1
    (1.22286, 3.712, None),
    (0.0, 0.103, None),  # 3: stop
    (-44.7527, 2.0, (1.53, 55.8)),
    (-1.0979, 0.15, None),  # 5
    (3.125, 0.5, (1.614, 25.6)),
    (0.93544, 0.457, None),
    (16.3852, 1.386, (1.53, 55.8)),
    (-2.24088, 1.3, None),
    (0.0, 0.3, (1.517, 64.2)),  # 10
    (0.0, 0.876, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-0.867294, 1.00054e-02, -1.63376e-03, -1.40452e-04, 1.00929e-05),
    2: (-0.719123, 1.98156e-02, -7.51264e-03, 7.86033e-04, -3.85019e-04),
    4: (3.0, -3.55734e-02, -3.12025e-02, 1.54325e-02, -1.6938e-02),
    5: (-3.44933, -7.42926e-02, 5.92692e-03, 2.1942e-03, -1.59713e-03),
    6: (-1.0, -1.16806e-01, 2.37448e-02, 3.43034e-04, -4.59413e-04),
    7: (-3.41183, -2.24934e-02, 4.80846e-03, -2.28082e-04, -1.52238e-04),
    8: (3.0, 4.3935e-02, -6.24335e-03, -3.22931e-04, 1.29709e-04),
    9: (-0.6031, 1.96186e-02, -1.90981e-03, 1.39267e-03, 0.0),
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
