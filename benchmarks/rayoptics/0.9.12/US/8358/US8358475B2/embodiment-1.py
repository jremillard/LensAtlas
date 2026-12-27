"""US8358475B2/embodiment-1: miniature camera lens, 4 elements, 4.28 mm, f/2.85. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 4.28 / 2.85

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.169, None),  # 1: stop
    (1.46043, 0.557, (1.544, 55.9)),
    (2.72529, 0.05, None),
    (3.1962, 0.3, (1.632, 23.4)),
    (3.2419, 0.86, None),  # 5
    (-0.86473, 0.395, (1.544, 55.9)),
    (-0.96427, 0.162, None),
    (1.87219, 0.662, (1.544, 55.9)),
    (1.70185, 1.0, None),
    (0.0, 0.3, (1.517, 64.2)),  # 10
    (0.0, 0.716, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.695869, 5.7342e-03, -1.00146e-02, 1.2311e-01, -4.06945e-01, 1.9339e-01, 1.39943e-01, -3.32217e-01),
    3: (-1.0, -5.33671e-01, -3.60266e-02, 6.00625e-01, -3.61951e-01, -1.98789e-01, -9.49336e-02, 1.9685e-01),
    4: (-1.0, -5.04292e-01, 8.52542e-02, 5.82525e-01, -1.5254e-01, -1.80119e-01, -5.28239e-01, 5.99525e-01),
    5: (-19.0958, 1.30308e-02, 1.66116e-01, 1.66505e-01, -4.02273e-01, 4.08541e-01, 1.53861e-02, -2.09721e-01),
    6: (-4.73993, -6.45941e-01, 6.37735e-01, -5.40412e-01, 2.69392e-01, 1.30774e-01, 1.72731e-01, -3.37538e-01),
    7: (-0.643389, -1.01404e-01, 1.34686e-01, -1.15553e-01, 1.38644e-01, 4.51398e-03, -4.14861e-02, 5.20903e-03),
    8: (-16.6996, -7.10174e-02, 4.24423e-02, -1.26548e-02, 9.73565e-04, 2.61978e-04, -4.84819e-05, 1.42624e-06),
    9: (-8.92465, -7.19955e-02, 2.4597e-02, -5.22922e-03, 4.18655e-04, -2.54288e-06, 4.7522e-07, -1.7395e-07),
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
