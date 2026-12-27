"""US12271053B2/embodiment-3: camera lens, 4 elements, 5.16 mm, f/2.04. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 5.16 / 2.04

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (16.0077, 0.7, (1.508, 64.2)),  # 1
    (2.8716, 0.554, None),
    (2.9868, 1.429, (1.787, 46.6)),
    (39.6058, 0.228, None),
    (0.0, 1.276, None),  # 5: stop
    (-3.4917, 2.314, (1.535, 56)),
    (-1.3621, 0.418, None),
    (0.0, -0.368, None),
    (3.4051, 0.666, (1.634, 20.4)),
    (1.4518, 1.0, None),  # 10
    (0.0, 0.7, (1.508, 64.2)),
    (0.0, 1.523, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (2.6862, -6.01982342e-03, -7.76549868e-03, 2.59792479e-03, -4.96877501e-04),
    7: (-3.79178, -4.39902314e-02, 1.03397543e-02, -2.03696189e-03, 1.74659109e-04),
    9: (-16.8719, -9.07710034e-03, 2.23083866e-03, -2.5174074e-04, 1.34331896e-05),
    10: (-6.60047, -1.71422336e-02, 3.02282724e-03, -3.41524099e-04, 1.74883312e-05),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 9}  # number: front surface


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
