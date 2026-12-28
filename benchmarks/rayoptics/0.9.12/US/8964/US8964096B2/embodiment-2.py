"""US8964096B2/embodiment-2: camera lens, 8 elements, 51.5 mm, f/1.44. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 51.5 / 1.44

ASPHERES = {  # surface: conic constant, A4, A6, A8, A10
    4: (0.0, -1.01e-06, -9.23e-10, -4.3e-12, 1.53e-14),
    12: (0.0, 2.53e-06, -9.11e-10, 1.21e-11, -3.07e-14),
}

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (57.429, 5.744, (1.834807, 42.7)),  # 1
    (582.707, 0.1, None),
    (24.497, 4.861, (1.904599, 35.4)),
    (42.17, 1.5, None),
    (78.28, 1.6, (1.761818, 37.2)),  # 5
    (17.331, 9.946, None),
    (0.0, 7.607, None),  # 7: stop
    (-21.793, 1.8, (1.84666, 23.7)),
    (125.879, 5.803, (1.83481, 42.7)),
    (-35.453, 0.2, None),  # 10
    (757.383, 4.5, (1.910822, 35.2)),
    (-87.538, 0.5, None),
    (-205.395, 5.445, (1.910822, 35.2)),
    (-30.329, 1.0, (1.761818, 26.6)),
    (-41.912, 37.7, None),  # 15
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
