"""US10197772B2/embodiment-2: camera lens, 5 elements, 6.3 mm, f/1.62. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 6.3 / 1.62

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-47.619, 1.2, (1.923, 20.9)),  # 1
    (-19.647, 2.491, None),
    (-2.89, 2.023, (1.65, 21.5)),
    (-9.478, 0.165, None),
    (13.652, 4.311, (1.804, 46.5)),  # 5
    (-5.907, -0.594, None),
    (0.0, 4.157, None),  # 7: stop
    (-45.959, 1.826, (1.544, 55.9)),
    (-1.767, 0.299, None),
    (-1.507, 0.8, (1.65, 21.5)),  # 10
    (-4.784, 2.0, None),
    (0.0, 0.55, (1.517, 64.2)),
    (0.0, 0.3, None),
    (0.0, 0.4, (1.517, 64.2)),
    (0.0, 0.104, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-1.8573, 4.058e-03, -1.873e-04, 0.0, 0.0),
    4: (5.5877, 8.5773e-03, 1.1328e-04, 0.0, 0.0),
    8: (-99.0, 1.7438e-03, -2.317e-04, -6.3537e-05, 6.6087e-06),
    9: (-6.1499, -9.6193e-03, 7.6908e-04, -9.525e-05, 1.0083e-05),
    10: (-6.9026, -1.3135e-02, 3.2825e-04, 1.7353e-04, -8.4039e-06),
    11: (-82.437, -8.9365e-03, 7.4608e-04, -1.0667e-05, 0.0),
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
