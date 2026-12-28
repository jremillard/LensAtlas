"""US8405755B2/embodiment-4: miniature camera lens, 4 elements, 4.88 mm, f/3.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 4.88 / 3.5

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (2.52212, 0.764, (1.834, 37.3)),  # 1
    (4.41448, 0.1, None),
    (0.0, 0.173, None),  # 3: stop
    (-4.6406, 0.4, (1.633, 23.4)),
    (4.32311, 0.204, None),  # 5
    (7.26194, 0.897, (1.544, 55.9)),
    (-2.92505, 0.1, None),
    (2.88177, 1.5, (1.544, 55.9)),
    (2.806, 0.963, None),
    (0.0, 0.7, (1.517, 64.2)),  # 10
    (0.0, 1.016, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    4: (-3.91311, -6.49641e-03, -2.79184e-02, 7.74638e-02, 1.86967e-01, -4.6953e-01, 0.0, 0.0),
    5: (-17.8246, 1.46572e-02, 1.91703e-02, -1.43461e-03, -9.26915e-03, 6.9496e-04, 0.0, 0.0),
    6: (-2.90912, 4.26823e-03, 2.27272e-03, 2.42212e-03, 4.65559e-04, -1.30246e-03, 0.0, 0.0),
    7: (0.0691437, 3.59515e-03, 4.53563e-03, -4.31317e-04, 7.64206e-04, -2.20064e-04, 0.0, 0.0),
    8: (-1.05269, -6.13171e-03, 7.55714e-04, 3.22042e-04, -9.22381e-05, -5.38502e-06, -2.27961e-06, 9.55732e-07),
    9: (-0.08218, -4.25289e-03, -1.23443e-03, 1.08962e-04, 3.79074e-05, -4.86763e-06, 8.92555e-07, -6.05662e-07),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8}  # number: front surface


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
