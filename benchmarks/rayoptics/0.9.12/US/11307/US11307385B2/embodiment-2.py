"""US11307385B2/embodiment-2: wide-angle lens, 4 elements, 0.82 mm, f/2.04. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
OBJECT_DISTANCE = 400.0
STOP = 3
EPD = 0.82 / 2.04

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-1.3, 0.387, (1.545, 56.1)),  # 1
    (4.505, 0.758, None),
    (0.0, 0.048, None),  # 3: stop
    (1.997, 0.467, (1.534, 55.9)),
    (2.398, 0.047, None),  # 5
    (0.612, 0.52, (1.544, 56)),
    (-0.465, -0.237, None),
    (0.0, 0.268, None),
    (-1.421, 0.252, (1.66, 20.4)),
    (0.909, 0.43, None),  # 10
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.228, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-23.591, 9.6033e-01, -2.0479e+00, 3.8572e+00, -4.8723e+00, 3.8257e+00, -1.6323e+00, 2.7899e-01),
    2: (52.751, 2.0063e+00, 1.615e+01, -2.9197e+02, 2.3746e+03, -1.0176e+04, 2.2559e+04, -2.0035e+04),
    4: (-32.818, -3.0645e-01, -3.8694e+00, -9.4723e+00, 3.1791e+01, -1.3654e+03, 0.0, 0.0),
    5: (-10.66, -5.3189e+00, 1.157e+01, -2.3019e+01, -5.6631e+01, 5.1078e+02, -1.2168e+03, 0.0),
    6: (-6.0078, -7.4817e-01, -3.3722e+00, -4.4766e+00, 1.9884e+01, 2.9065e+01, 0.0, 0.0),
    7: (-9.2765, 3.9044e-01, -1.4687e+01, 4.3983e+01, 5.1225e+01, -4.3911e+02, 5.4789e+02, 0.0),
    9: (-0.20758, 3.2501e+00, -7.2681e+01, 5.1304e+02, -1.8727e+03, 3.9568e+03, -4.8205e+03, 2.7018e+03),
    10: (-15.875, -1.014e+00, -1.3245e+00, 3.2284e+01, -1.2084e+02, 2.1073e+02, -1.8297e+02, 6.405e+01),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 9}  # number: front surface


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
