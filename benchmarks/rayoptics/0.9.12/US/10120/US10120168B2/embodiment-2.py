"""US10120168B2/embodiment-2: camera lens, 4 elements, 14.83 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 14.83 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -1.372, None),  # 1: stop
    (5.938290845, 1.5, (1.544, 55.96)),
    (8.686181682, 0.025, None),
    (8.079988806, 0.403, (1.66, 20.4)),
    (5.271911755, 0.554, None),  # 5
    (5.656216466, 2.231, (1.544, 55.96)),
    (31.96761172, 5.587, None),
    (13.23573939, 2.547, (1.66, 20.4)),
    (7.228268143, 1.853, None),
    (0.0, 0.5, (1.517, 64.13)),  # 10
    (0.0, 1.297, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-3.793403, 1.161368e-03, -5.556517e-05, 3.052165e-06, -1.554392e-07, 9.134185e-10),
    3: (0.0, -1.806027e-03, 2.96319e-05, -7.088976e-07, -4.510374e-08, 4.838283e-10),
    4: (0.0, 1.511562e-03, -1.586178e-04, 3.393869e-06, -7.116014e-09, -7.546699e-10),
    5: (0.0, 2.293372e-05, -8.227715e-05, 1.311997e-06, -6.16517e-08, -2.450212e-09),
    6: (0.0, -3.506152e-03, 1.124016e-04, -2.538111e-06, 4.129851e-08, -2.548543e-09),
    7: (0.0, -1.583943e-03, 1.734787e-05, 4.011168e-07, -3.247089e-08, 2.584187e-09),
    8: (0.0, -3.508283e-03, -2.399801e-04, 2.832143e-05, -2.770861e-06, 9.256482e-08),
    9: (-1.890456, -3.63904e-03, 4.439825e-05, -5.741665e-06, 3.155094e-07, -4.090998e-09),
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
