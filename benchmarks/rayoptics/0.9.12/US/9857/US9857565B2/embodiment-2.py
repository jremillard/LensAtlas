"""US9857565B2/embodiment-2: camera lens, 7 elements, 3.557 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 3.557 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (84.50032343, 8.661, (1.723, 37.99)),  # 1
    (12.27756724, 8.207, None),
    (-51.82961497, 2.438, (1.569, 56.04)),
    (11.08797438, 3.599, None),
    (161.8571127, 25.094, (2.003, 19.32)),  # 5
    (-36.76362886, 6.519, None),
    (0.0, 0.557, None),  # 7: stop
    (15.45284614, 8.394, (1.497, 81.61)),
    (-11.37269533, 0.103, None),
    (-11.28335292, 0.754, (2.003, 19.32)),  # 10
    (-24.3333425, 0.05, None),
    (12.22948801, 5.184, (1.517, 64.2)),
    (-53.85479992, 4.039, None),
    (10.24248028, 3.469, (1.65, 21.4)),
    (9.905446436, 1.5, None),  # 15
    (0.0, 0.3, (1.517, 64.2)),
    (0.0, 1.15, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    14: (-3.009192, 7.858441e-06, -4.708879e-06, -4.08152e-07, 2.757821e-09),
    15: (-4.959133, 7.579078e-04, -6.727558e-06, -9.329642e-07, 1.6774e-08),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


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
