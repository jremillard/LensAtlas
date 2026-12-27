"""US9759892B2/embodiment-5: wide-angle lens, 6 elements, 3.62 mm, f/2.05. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 3.62 / 2.05

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (11.855, 0.6, (1.589, 61.3)),  # 1
    (2.903, 2.601, None),
    (-13.624, 3.2, (1.639, 23.5)),
    (-8.42, 1.492, None),
    (-4.089, 1.225, (1.535, 55.7)),  # 5
    (-3.793, -0.401, None),
    (0.0, 2.735, None),  # 7: stop
    (12.725, 3.46, (1.729, 54.5)),
    (-3.484, 0.01, (1.514, 38.8)),
    (-3.483, 0.5, (1.847, 23.8)),  # 10
    (-7.064, 1.0, None),
    (0.0, 0.3, (1.517, 64.2)),
    (0.0, 1.0, None),
    (0.0, 0.5, (1.517, 64.2)),
    (0.0, 4.672, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-62.449, -4.2179e-03, 3.818e-04, -4.2989e-05, 1.7348e-06),
    4: (-7.4314, -1.4953e-03, 1.7438e-04, -2.7044e-05, 4.4527e-06),
    5: (1.4001, 8.0699e-03, 5.3549e-04, 5.8715e-05, 1.2763e-05),
    6: (1.1118, 6.9977e-03, 5.0724e-04, 1.6698e-06, 1.8212e-05),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 6: 10}  # number: front surface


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
