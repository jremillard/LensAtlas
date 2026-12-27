"""US9013812B2/example-3: wide-angle lens, 5 elements, 1.81 mm, f/2.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.81 / 2.2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (6.435, 0.55, (1.8042, 46.5)),  # 1
    (1.898, 1.236, None),
    (-3.007, 0.516, (1.5312, 56)),
    (150.0, 1.0, None),
    (0.0, 0.0, None),  # 5: stop
    (3.259, 2.6, (1.5312, 56)),
    (-2.466, 0.32, None),
    (4.347, 2.211, (1.7725, 49.6)),
    (-2.201, 0.55, (1.9229, 20.9)),
    (18.103, 0.15, None),  # 10
    (0.0, 0.5, (1.5163, 64.1)),
    (0.0, 1.644, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    3: (0.0, 1.234e-01, -3.962e-02, 9.652e-03, -1.037e-03, 0.0, 0.0, 0.0),
    4: (0.0, 1.506e-01, -1.162e-03, -5.841e-03, 3.129e-03, 6.55e-03, 3.767e-03, -1.68e-03),
    6: (0.0, 1.086e-02, 1.191e-02, -1.117e-02, 2.39e-03, 0.0, 0.0, 0.0),
    7: (0.0, 5.589e-03, 1.365e-02, -6.439e-03, 1.599e-03, 0.0, 0.0, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6}  # number: front surface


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
