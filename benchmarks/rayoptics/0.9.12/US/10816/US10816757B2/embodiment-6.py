"""US10816757B2/embodiment-6: camera lens, 5 elements, 4.879 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 4.879 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (12.5, 0.6, (1.7847, 25.7197)),  # 1
    (3.899803314, 3.253, None),
    (5.721586842, 2.026, (1.816, 46.5692)),
    (-37.04148058, 0.367, None),
    (0.0, 2.394, None),  # 5: stop
    (-3.477619789, 1.15, (1.5112, 56.8)),
    (-2.822943449, 0.05, None),
    (6.311267775, 3.841, (1.7, 48.1099)),
    (-3.787878788, 0.001, None),
    (-3.787878788, 0.797, (1.9229, 18.8955)),  # 10
    (12.5, 0.27, None),
    (0.0, 0.61, (1.517, 64.13)),
    (0.0, 1.39, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    6: (0.9960701, -2.499999e-03, -2.153521e-03, 2.598767e-03, -1.748486e-03, 6.299144e-04, -1.119857e-04, 7.875472e-06),
    7: (0.2820162, 9.472432e-03, -8.990167e-03, 6.555059e-03, -2.598665e-03, 5.975265e-04, -7.285253e-05, 3.753844e-06),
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
