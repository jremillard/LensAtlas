"""US10007086B2/embodiment-2: wide-angle lens, 8 elements, 2.27 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 2.27 / 2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (8.04, 1.037, (1.804, 46.6)),  # 1
    (2.158, 1.989, None),
    (-17.784, 0.6, (1.804, 46.6)),
    (4.748, 0.134, None),
    (7.469, 2.548, (1.959, 17.5)),  # 5
    (-11.851, 0.1, None),
    (0.0, 0.1, None),  # 7: stop
    (14.046, 2.102, (1.729, 54.7)),
    (-4.571, 0.1, None),
    (-6.343, 0.6, (1.959, 17.5)),  # 10
    (12.201, 0.1, None),
    (11.628, 2.49, (1.772, 49.6)),
    (-8.425, 0.1, None),
    (7.078, 1.901, (1.729, 54.7)),
    (59.625, 0.1, None),  # 15
    (5.528, 0.8, (1.544, 55.9)),
    (8.984, 1.5, None),
    (0.0, 0.4, (1.517, 64.2)),
    (0.0, 2.001, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    16: (1.2214, -6.106e-04, 4.4153e-04, -6.2052e-06, -3.7246e-06, 2.9846e-08),
    17: (7.2932, 3.2375e-03, 1.9146e-04, 9.6665e-05, -1.2434e-05, 4.6206e-08),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10, 6: 12, 7: 14, 8: 16}  # number: front surface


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
