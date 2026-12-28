"""US20130033768A1/embodiment-2: camera lens, 8 elements, 23.28 mm, f/1.85. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 23.28 / 1.85

ASPHERES = {  # surface: conic constant, A4, A6, A8, A10
    4: (0.0, -3.65895e-05, -2.02766e-07, 1.66758e-10, -6.21785e-12),
    11: (0.0, -1.28119e-05, 2.85341e-08, 0.0, 0.0),
    12: (0.0, 2.49503e-05, -3.18958e-08, 2.80615e-10, -6.64956e-13),
}

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (52.254, 1.0, (1.487, 70.44)),  # 1
    (13.715, 5.495, None),
    (25.387, 1.0, (1.589, 61.25)),
    (14.61, 3.0, None),
    (18.86, 4.197, (1.835, 42.72)),  # 5
    (1119.73, 9.292, None),
    (0.0, 4.238, None),  # 7: stop
    (-11.656, 1.0, (1.755, 27.53)),
    (45.55, 4.655, (1.618, 63.4)),
    (-16.688, 0.4, None),  # 10
    (31.808, 5.0, (1.801, 45.45)),
    (-26.041, 1.005, None),
    (138.976, 1.0, (1.697, 55.46)),
    (20.701, 7.603, None),
    (344.293, 3.74, (1.618, 63.4)),  # 15
    (-33.618, 22.374, None),
]


def build():
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = 1e10
    for number, (radius, thickness, glass) in enumerate(ROWS, start=1):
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


lens = build()
out = {"f": first_order(lens).efl}
out["bf"] = first_order(lens).bfl
print(json.dumps(out))
