"""US11480757B2/embodiment-3: telephoto lens, 3 elements, 27.53 mm, f/3.32. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 27.53 / 3.32

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (7.805, 1.259, (1.623, 25.7)),  # 1
    (22.902, 0.119, None),
    (11.177, 1.312, (1.642, 21.8)),
    (4.15, 1.157, None),
    (17.719, 1.283, (1.804, 46.6)),  # 5
    (-34.929, -0.189, None),
    (0.0, 5.189, None),  # 7: stop
    (0.0, 13.007, (1.676, 51.4)),
    (0.0, 1.0, None),
    (0.0, 0.21, (1.517, 64.2)),  # 10
    (0.0, 9.758, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.38718, -3.795e-04, -1.8712e-04, 2.7e-05, -1.8557e-06, 5.1445e-08, -4.3754e-10, 0.0),
    2: (0.0, -5.3294e-03, 7.5432e-04, -1.3298e-05, -4.3561e-06, 3.5966e-07, -1.1594e-08, 1.4445e-10),
    3: (0.0, -7.6402e-03, 1.3065e-03, -8.4048e-05, 7.3212e-07, 1.7727e-07, -8.8439e-09, 1.3832e-10),
    4: (0.0, -5.1541e-03, 5.1336e-04, -8.8447e-05, 9.8197e-06, -7.6982e-07, 3.5066e-08, -7.3391e-10),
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
