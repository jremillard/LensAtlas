"""US10268020B2/embodiment-5: camera lens, 5 elements, 3.17 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 3.17 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (64.46307652, 5.276, (1.618, 49.82)),  # 1
    (8.949930796, 4.791, None),
    (-22.26467862, 1.929, (1.565, 54.5)),
    (5.000532284, 1.974, None),
    (16.61487319, 18.633, (2.003, 19.32)),  # 5
    (16.65021415, 0.415, None),
    (0.0, -0.365, None),  # 7: stop
    (7.33612703, 5.57, (1.565, 58)),
    (-16.77952471, 0.05, None),
    (25.60485604, 3.58, (1.497, 81.61)),  # 10
    (-7.13360023, 1.0, None),
    (0.0, 0.85, (1.517, 64.13)),
    (0.0, 8.293, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (1.412702, -1.310044e-05, -1.743499e-07, 3.041586e-08, -3.048822e-10),
    4: (-0.6312456, -2.630883e-04, -1.406703e-05, 6.508433e-07, -9.544976e-09),
    8: (-6.591778, 1.398254e-03, -6.023888e-05, 1.549019e-06, -5.230985e-09),
    9: (3.877982, 9.226124e-04, 1.819351e-05, 1.157972e-07, -6.752057e-09),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10}  # number: front surface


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
