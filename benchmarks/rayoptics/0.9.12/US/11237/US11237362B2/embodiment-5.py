"""US11237362B2/embodiment-5: wide-angle lens, 4 elements, 0.96 mm, f/2.04. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
OBJECT_DISTANCE = 400.0
STOP = 3
EPD = 0.96 / 2.04

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-2.172, 0.25, (1.545, 56.1)),  # 1
    (1.221, 0.18, None),
    (0.0, 0.095, None),  # 3: stop
    (-5.281, 0.838, (1.544, 56)),
    (-1.088, 0.03, None),  # 5
    (1.2, 1.008, (1.544, 56)),
    (-0.421, 0.074, None),
    (-0.3, 0.357, (1.669, 19.4)),
    (-0.673, 0.43, None),
    (0.0, 0.21, (1.517, 64.2)),  # 10
    (0.0, 0.393, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (-99.0, 2.2278e+00, -1.1346e+01, 7.7001e+01, -3.9937e+02, 1.2899e+03, -2.23e+03, 1.554e+03, 0.0, 0.0),
    2: (0.0, -1.5614e+00, 5.5269e+02, -2.3588e+04, 5.7614e+05, -8.308e+06, 6.9689e+07, -3.1086e+08, 5.6452e+08, 0.0),
    4: (0.0, 7.414e-01, 7.7492e+00, -4.2029e+01, 6.6424e+01, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (0.0, -1.012e+00, 6.2422e+00, -2.6803e+01, 6.8645e+01, -8.23e+01, 3.7724e+01, 0.0, 0.0, 0.0),
    6: (-32.236, 9.2499e-01, -4.6914e+00, 2.0332e+01, -6.8215e+01, 1.5016e+02, -2.0122e+02, 1.5121e+02, -4.947e+01, 0.0),
    7: (-4.7117, -2.0957e+00, 1.7385e+01, -8.4218e+01, 2.3425e+02, -3.8508e+02, 3.6794e+02, -1.8574e+02, 3.7484e+01, 0.0),
    8: (-2.4259, -8.1548e-01, 1.2564e+01, -6.5207e+01, 1.7802e+02, -2.6508e+02, 1.8932e+02, -1.1204e+01, -6.3391e+01, 2.6103e+01),
    9: (-0.91682, 1.1386e+00, -2.2953e-01, 1.6635e+00, -1.4043e+01, 4.4274e+01, -7.1367e+01, 5.7783e+01, -1.9066e+01, 5.5543e-01),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8}  # number: front surface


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
