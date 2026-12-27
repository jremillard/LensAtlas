"""US11467376B2/embodiment-3: telephoto lens, 4 elements, 28.51 mm, f/3.56. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 28.51 / 3.56

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (7.299, 2.14, (1.835, 42.7)),  # 1
    (13.445, 0.05, (1.485, 53.2)),
    (13.445, 0.984, (1.847, 23.8)),
    (6.881, 1.188, None),
    (-29.775, 1.256, (1.497, 81.3)),  # 5
    (-12.194, -0.471, None),
    (0.0, 5.471, None),  # 7: stop
    (0.0, 13.007, (1.741, 52.7)),
    (0.0, 1.0, None),
    (0.0, 0.21, (1.517, 64.2)),  # 10
    (0.0, 8.634, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    5: (0.0, -1.2064e-03, -1.8962e-06, 4.6904e-06, -9.7443e-07, 1.4688e-07, -1.062e-08, 3.0104e-10),
    6: (0.0, -6.9143e-04, -2.1176e-05, 1.3651e-05, -2.6511e-06, 3.1621e-07, -1.9557e-08, 4.9278e-10),
}  # fmt: skip

ELEMENTS = {1: 1, 3: 3, 4: 5}  # number: front surface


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
