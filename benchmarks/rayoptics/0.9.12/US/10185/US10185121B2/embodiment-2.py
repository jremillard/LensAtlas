"""US10185121B2/embodiment-2: miniature camera lens, 4 elements, 1.057 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
OBJECT_DISTANCE = 600.0
STOP = 3
EPD = 1.057 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.331813714, 0.228, (1.535, 56.27)),  # 1
    (-8.446919667, 0.014, None),
    (0.0, 0.06, None),  # 3: stop
    (-14.45806528, 0.347, (1.535, 56.27)),
    (-0.517646901, 0.092, None),  # 5
    (-0.200271154, 0.186, (1.642, 22.455)),
    (-0.304751928, 0.025, None),
    (0.655352231, 0.271, (1.642, 22.455)),
    (0.618418086, 0.141, None),
    (0.0, 0.21, (1.517, 64.13)),  # 10
    (0.0, 0.305, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (-4.308951, 4.096948e-01, -1.586217e+01, -4.376258e+02, 2.666734e+04, -5.679208e+05, 6.29785e+06, -3.796686e+07, 1.127544e+08, -1.170157e+08),
    2: (618.052, -4.442368e+00, 4.262068e+02, -3.115787e+04, 1.296275e+06, -3.299585e+07, 5.22521e+08, -5.032166e+09, 2.701862e+10, -6.206941e+10),
    4: (-12.04081, -4.740325e+00, 2.744045e+02, -1.75758e+04, 6.196136e+05, -1.3296e+07, 1.73596e+08, -1.338851e+09, 5.554209e+09, -9.501532e+09),
    5: (-21.31466, -1.9531e+01, 4.528299e+02, -1.043515e+04, 1.652989e+05, -1.718422e+06, 1.147029e+07, -4.647002e+07, 1.012471e+08, -8.843804e+07),
    6: (-1.90081, -6.791635e+00, 3.105206e+02, -9.50281e+03, 1.81094e+05, -2.143959e+06, 1.602318e+07, -7.334189e+07, 1.867505e+08, -2.018276e+08),
    7: (-6.294464, -1.37589e+01, 3.293478e+02, -4.944519e+03, 4.922497e+04, -3.179791e+05, 1.305551e+06, -3.258203e+06, 4.460982e+06, -2.534585e+06),
    8: (-0.6268062, -5.444732e-01, -1.069172e+01, 7.776263e+01, -3.728942e+02, 1.134101e+03, -2.096031e+03, 2.161775e+03, -1.135789e+03, 2.377931e+02),
    9: (-18.66268, 2.511365e+00, -1.678163e+01, 5.702203e+01, -1.268612e+02, 1.84478e+02, -1.709528e+02, 9.427931e+01, -2.779823e+01, 3.357036e+00),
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
