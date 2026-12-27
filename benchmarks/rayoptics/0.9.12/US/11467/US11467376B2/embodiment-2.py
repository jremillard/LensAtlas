"""US11467376B2/embodiment-2: telephoto lens, 3 elements, 27.06 mm, f/3.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 27.06 / 3.4

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.749, None),  # 1: stop
    (10.793, 2.886, (1.85, 32.3)),
    (0.0, 0.345, None),
    (-43.535, 0.5, (1.669, 19.5)),
    (13.794, 1.554, None),  # 5
    (-6.66, 0.859, (1.544, 56)),
    (-5.809, -0.566, None),
    (0.0, 5.566, None),
    (0.0, 13.007, (1.729, 54.7)),
    (0.0, 1.0, None),  # 10
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 8.314, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    4: (0.0, 6.5186e-05, -2.8624e-05, 1.4389e-05, -2.1419e-06, 1.2771e-07, -2.88e-09, 0.0),
    5: (0.0, -1.1384e-04, -6.3809e-05, 2.2786e-05, -2.5968e-06, 1.0293e-07, -1.2333e-09, 0.0),
    6: (0.0, -1.2073e-03, -5.7425e-05, 1.0022e-05, 3.543e-06, -7.2233e-07, 4.9945e-08, -1.1579e-09),
    7: (0.0, -4.4688e-04, -1.0446e-05, 3.1241e-06, 2.0311e-06, -3.4905e-07, 2.2514e-08, -4.7601e-10),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6}  # number: front surface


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
