"""US9753249B2/table-12: camera lens, 6 elements, 8.87 mm, f/1.65. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 8.87 / 1.65

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (32.99, 0.75, (1.603, 38)),  # 1
    (7.094, 1.095, None),
    (11.015, 1.913, (1.804, 46.6)),
    (43.579, 5.616, None),
    (6.137, 1.267, (1.544, 56)),  # 5
    (6.578, 0.683, None),
    (0.0, 0.592, None),  # 7: stop
    (-8.932, 3.372, (1.741, 52.6)),
    (-7.429, 0.1, None),
    (5.624, 3.924, (1.544, 56)),  # 10
    (-9.662, 0.146, None),
    (-12.333, 3.322, (1.66, 20.4)),
    (7.231, 1.0, None),
    (0.0, 0.3, (1.517, 64.2)),
    (0.0, 0.3, None),  # 15
    (0.0, 0.4, (1.517, 64.2)),
    (0.0, 2.224, None),
]

ASPHERES = {  # surface: K, A4, A6
    5: (-1.6343, 3.1621e-05, 4.1758e-05),
    6: (-1.4237, -9.2043e-04, 8.8975e-05),
    8: (0.20673, 0.0, 0.0),
    9: (-0.16948, 0.0, 0.0),
    10: (-0.75953, -1.4529e-04, -6.2186e-06),
    11: (-7.5026, -5.9395e-05, -1.1683e-05),
    12: (0.082804, 1.2932e-03, -3.4402e-05),
    13: (0.28098, 1.9761e-03, 4.559e-05),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10, 6: 12}  # number: front surface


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
