"""US12481131B2/embodiment-8: wide-angle lens, 8 elements, 4.11 mm, f/1.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 4.11 / 1.7

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (10.66, 1.0, (1.618, 63.3)),  # 1
    (3.85, 3.959, None),
    (-11.93, 1.717, (1.487, 70.2)),
    (-16.05, 1.724, None),
    (-5.96, 2.341, (1.618, 63.3)),  # 5
    (-7.36, 0.678, None),
    (0.0, -0.578, None),  # 7: stop
    (6.03, 1.524, (1.618, 63.3)),
    (23.95, 0.005, (1.514, 38.8)),
    (23.95, 0.6, (1.959, 17.5)),  # 10
    (13.26, 0.569, None),
    (5.66, 1.912, (1.729, 54.7)),
    (42.12, 0.959, None),
    (14.48, 1.54, (1.85, 30)),
    (-7.56, 0.05, None),  # 15
    (-10.01, 0.7, (1.946, 17.9)),
    (11.16, 1.0, None),
    (0.0, 0.5, (1.517, 64.2)),
    (0.0, 3.102, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    14: (-24.2386, -1.839648e-03, -5.6256626e-05, -3.4513996e-05, 6.5818113e-06, -2.624365e-07),
    15: (-1.96698, 2.73974e-04, -2.9012243e-05, -4.9014534e-06, 2.9694918e-06, -6.0712146e-08),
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
