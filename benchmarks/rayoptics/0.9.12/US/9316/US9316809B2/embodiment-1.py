"""US9316809B2/embodiment-1: miniature camera lens, 4 elements, 1.97 mm, f/2.06. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 1.97 / 2.06

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.159, None),  # 1: stop
    (0.75, 0.408, (1.544, 55.9)),
    (2.169, 0.154, None),
    (-2.612, 0.2, (1.64, 23.3)),
    (-2.708, 0.273, None),  # 5
    (-1.934, 0.2, (1.64, 23.3)),
    (-3.901, 0.03, None),
    (0.714, 0.327, (1.544, 55.9)),
    (0.644, 0.3, None),
    (0.0, 0.21, (1.517, 64.2)),  # 10
    (0.0, 0.212, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-1.1513, 2.1559e-01, 2.7906e+00, -3.0003e+01, 1.7781e+02, -5.1385e+02, 5.3147e+02, 0.0),
    3: (-88.034, 1.0481e+00, -1.5824e+01, 1.5625e+02, -1.1705e+03, 4.4617e+03, -6.833e+03, 0.0),
    4: (-15.557, -5.2074e-01, -1.4289e+01, 1.8341e+02, -1.551e+03, 6.7866e+03, -1.1151e+04, 0.0),
    5: (-19.63, -8.0509e-02, -9.16e+00, 8.0957e+01, -4.0631e+02, 1.1906e+03, -1.0393e+03, 0.0),
    6: (-82.701, 1.8731e+00, -1.848e+01, 1.2379e+02, -6.8441e+02, 2.3085e+03, -4.2996e+03, 3.3215e+03),
    7: (-3.9456, 1.7226e-01, 4.804e+00, -3.6457e+01, 1.0829e+02, -1.7997e+02, 1.6462e+02, -6.3594e+01),
    8: (-10.543, -1.7679e+00, 4.1496e+00, -7.5147e+00, 1.1079e+01, -1.0597e+01, 5.5149e+00, -1.1819e+00),
    9: (-3.8582, -1.5882e+00, 4.1663e+00, -8.4526e+00, 1.0955e+01, -8.3515e+00, 3.3893e+00, -5.6217e-01),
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
