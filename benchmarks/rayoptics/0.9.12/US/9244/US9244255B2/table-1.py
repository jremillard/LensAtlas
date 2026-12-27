"""US9244255B2/table-1: camera lens, 5 elements, 3.64 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 3.64 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (18.5, 1.85, (1.54, 56)),  # 1
    (3.3, 3.48, None),
    (29.9, 5.19, (1.62, 26)),
    (46.9, 0.41, None),
    (0.0, 1.01, None),  # 5: stop
    (22.6, 3.79, (1.54, 56)),
    (-3.3, 0.09, None),
    (13.0, 4.18, (1.6, 68)),
    (-5.9, 0.0, None),
    (-5.9, 2.01, (1.92, 19)),  # 10
    (38.4, 2.0, None),
    (0.0, 0.6, None),
    (0.0, 0.64, None),
]

ASPHERES = {  # surface: K, A2, A3, A4, A5
    1: (-1.0, 1.74e-04, -1e-05, 0.0, 0.0),
    2: (-1.854613, -2.5e-04, -8e-06, -4e-06, 0.0),
    3: (-399.095496, 4.8e-05, -9.8e-05, 6e-06, 0.0),
    4: (-1.0, 2.952e-03, 1.623e-03, -7.28e-04, 1.5e-04),
    6: (-1.0, -1.401e-03, 4.47e-04, 4e-06, -3e-06),
    7: (-1.927943, 3.3e-05, -2.02e-04, 4.1e-05, -4e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10}  # number: front surface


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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, *terms],  # starts with r^1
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
