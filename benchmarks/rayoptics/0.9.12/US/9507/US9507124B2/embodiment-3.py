"""US9507124B2/embodiment-3: miniature camera lens, 4 elements, 1.55 mm, f/2.65. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 1.55 / 2.65

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.986, 0.25, (1.639, 23.5)),  # 1
    (0.625, 1.064, None),
    (0.0, 0.07, None),  # 3: stop
    (3.844, 0.783, (1.535, 55.7)),
    (-1.989, 0.224, None),  # 5
    (14.57, 0.559, (1.535, 55.7)),
    (-0.655, 0.07, None),
    (-7.216, 0.255, (1.639, 23.5)),
    (1.216, 0.5, None),
    (0.0, 0.3, (1.517, 64.2)),  # 10
    (0.0, 0.648, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.55452, 7.2576e-01, -1.037e+00, 3.4316e+00, -4.3967e+00, 1.488e+00, 0.0, 0.0),
    2: (-1.8556, 1.8134e+00, 3.6532e-01, 3.9634e+00, -7.879e+00, -7.3464e+00, 0.0, 0.0),
    4: (-52.636, -3.0813e-02, -3.6767e+00, 3.6259e+01, -2.1885e+02, 6.2334e+02, -7.0874e+02, 0.0),
    5: (5.3412, -1.8162e-01, -1.3971e+00, 3.427e+00, -4.5028e+00, 3.9044e+00, -1.7012e+00, 0.0),
    6: (42.763, 1.1845e-02, -1.171e+00, -4.9107e-01, 2.5225e+00, -9.1187e-01, 2.5721e-01, 0.0),
    7: (-6.6275, -7.9599e-02, -2.0887e+00, 5.4114e+00, -6.2735e+00, 2.9616e+00, -1.1138e-01, 0.0),
    8: (68.484, 1.37e+00, -9.5372e+00, 2.3837e+01, -2.7679e+01, 1.1376e+01, 4.5134e+00, -4.0926e+00),
    9: (-8.8786, 5.8125e-01, -3.8754e+00, 9.8604e+00, -1.3766e+01, 1.1082e+01, -4.8026e+00, 8.5274e-01),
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
