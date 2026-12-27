"""US12242135B2/table-1: camera lens, 6 elements, 10.238 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 10.238 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (11.92, 1.55, (1.776, 49.6)),  # 1
    (22.51, 1.902, None),
    (-13.228, 0.6, (1.582, 41.5)),
    (6.264, 3.693, None),
    (12.284, 4.73, (1.888, 40.8)),  # 5
    (-20.663, 0.1, None),
    (0.0, 0.76, None),  # 7: stop
    (9.489, 3.515, (1.707, 48.8)),
    (-6.589, 1.147, (1.813, 24.1)),
    (21.003, 4.187, None),  # 10
    (49.705, 3.5, (1.579, 62)),
    (6433.696, 0.52, None),
    (0.0, 0.4, (1.519, 64.2)),
    (0.0, 0.562, None),
    (0.0, 0.4, (1.519, 64.2)),  # 15
    (0.0, 0.435, None),
]

ASPHERES = {  # surface: K, A4
    3: (0.5442806, 2.165512e-04),
    4: (-1.567027, 5.90281e-04),
    11: (0.0, -1.948717e-03),
    12: (0.0, -8.032534e-04),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 9, 6: 11}  # number: front surface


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
