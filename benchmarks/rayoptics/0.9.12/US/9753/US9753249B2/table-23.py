"""US9753249B2/table-23: camera lens, 7 elements, 9.44 mm, f/1.65. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 9.44 / 1.65

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-6.612, 0.75, (1.606, 43.7)),  # 1
    (-23.335, 0.972, None),
    (-6.64, 1.238, (1.804, 46.6)),
    (-6.486, 1.013, None),
    (0.0, -0.863, None),  # 5: stop
    (8.299, 1.419, (1.804, 46.6)),
    (12.832, 2.717, None),
    (10.063, 2.17, (1.741, 52.6)),
    (-23.938, 0.1, None),
    (26.302, 2.083, (1.804, 46.6)),  # 10
    (-10.773, 0.01, (1.514, 38.8)),
    (-10.773, 3.8, (1.847, 23.8)),
    (10.636, 1.0, None),
    (0.0, 0.3, (1.517, 64.2)),
    (0.0, 0.3, None),  # 15
    (0.0, 0.4, (1.517, 64.2)),
    (0.0, 3.594, None),
]

ASPHERES = {  # surface: K, A4, A6
    8: (-1.3805, -8.0081e-05, 0.0),
    9: (2.2395, 2.9676e-04, 1.8142e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 7: 12}  # number: front surface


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
