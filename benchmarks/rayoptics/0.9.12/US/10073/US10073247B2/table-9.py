"""US10073247B2/table-9: wide-angle lens, 5 elements, 1.94 mm, f/1.25. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.94 / 1.25

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (112.493, 1.0, (1.816, 23.8)),  # 1
    (3.119, 3.31, None),
    (5.34, 1.25, (1.816, 23.8)),
    (11.016, 0.95, None),
    (-3.898, 1.64, (1.616, 23.5)),  # 5
    (-3.114, -0.05, None),
    (0.0, 0.15, None),  # 7: stop
    (7.602, 2.62, (1.816, 23.8)),
    (-4.071, 0.086, None),
    (-3.749, 0.8, (1.508, 64.1)),  # 10
    (-9.936, 1.0, None),
    (0.0, 0.4, (1.508, 64.2)),
    (0.0, 1.844, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (1.819, -9.8123e-03, 1.3534e-03, -4.3576e-04, 1.2503e-04),
    6: (0.18855, -5.932e-04, 1.5036e-03, -4.0257e-04, 6.6936e-05),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10}  # number: front surface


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
