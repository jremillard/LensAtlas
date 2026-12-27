"""US11480757B2/embodiment-5: telephoto lens, 3 elements, 27.75 mm, f/3.34. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 27.75 / 3.34

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (6.46, 1.561, (1.639, 23.5)),  # 1
    (18.943, 0.04, None),
    (10.94, 1.085, (1.66, 20.4)),
    (3.873, 1.256, None),
    (20.492, 1.226, (1.804, 46.6)),  # 5
    (-33.022, -0.188, None),
    (0.0, 5.188, None),  # 7: stop
    (0.0, 13.007, (1.772, 49.6)),
    (0.0, 1.0, None),
    (0.0, 0.21, (1.517, 64.2)),  # 10
    (0.0, 9.647, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.71817, -1.7898e-03, 8.4072e-05, -3.6247e-07, 4.2804e-07, -1.0923e-07, 7.2455e-09, -1.5904e-10),
    2: (0.0, -7.0552e-03, 1.3391e-03, -1.0644e-04, 2.6781e-09, 5.1861e-07, -2.9438e-08, 5.1201e-10),
    3: (0.0, -4.1561e-03, 5.9099e-04, -1.1956e-05, -9.1976e-06, 1.1935e-06, -5.8466e-08, 1.0318e-09),
    4: (0.0, -1.2114e-03, -7.7809e-04, 7.2575e-05, -7.035e-07, -6.3639e-07, 5.8423e-08, -1.8309e-09),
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
