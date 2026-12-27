"""US11480757B2/embodiment-4: telephoto lens, 3 elements, 27.76 mm, f/3.34. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 27.76 / 3.34

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (11.362, 1.591, (1.566, 37.4)),  # 1
    (-22.269, 0.04, None),
    (4.328, 1.001, (1.614, 26)),
    (2.345, 1.564, None),
    (-434.783, 1.063, (1.804, 46.6)),  # 5
    (-15.421, -0.411, None),
    (0.0, 5.411, None),  # 7: stop
    (0.0, 13.007, (1.772, 49.6)),
    (0.0, 1.0, None),
    (0.0, 0.21, (1.517, 64.2)),  # 10
    (0.0, 9.561, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (2.0017, 2.0339e-03, -1.2045e-04, -1.9495e-06, 1.724e-06, -1.7902e-07, 7.8405e-09, -1.2366e-10),
    2: (0.0, 6.1213e-03, -8.6629e-04, 8.7635e-05, -2.8844e-06, -2.3725e-07, 2.2096e-08, -4.9257e-10),
    3: (0.0, -1.1716e-02, 3.1492e-04, 1.2313e-05, 2.3541e-06, -7.185e-07, 4.987e-08, -1.1492e-09),
    4: (-1.0, -2.0518e-02, 2.4736e-03, -2.7246e-04, 2.7648e-05, -2.1828e-06, 1.0406e-07, -2.1139e-09),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5}  # number: front surface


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
