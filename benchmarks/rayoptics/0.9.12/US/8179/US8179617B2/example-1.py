"""US8179617B2/example-1: wide-angle lens, 16 elements, 17.3 mm, f/4.08. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 17.3 / 4.08

ASPHERES = {  # surface: conic constant, A4, A6, A8, A10
    4: (-0.604712, 2.34342e-07, -5.84547e-08, 2.31497e-10, -8.25084e-13),
}

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (39.032, 3.5, (1.78472, 25.7)),  # 1
    (27.725, 6.93, None),
    (31.865, 3.5, (1.58313, 59.4)),
    (13.517, 13.14, None),
    (91.868, 2.2, (1.497, 81.5)),  # 5
    (15.964, 7.78, None),
    (107.797, 7.29, (1.65412, 39.7)),
    (-19.345, 1.4, (1.83481, 42.7)),
    (35.295, 1.5, None),
    (44.257, 6.95, (1.65412, 39.7)),  # 10
    (-13.418, 1.0, (1.7725, 49.6)),
    (-62.398, 0.6, None),
    (48.27, 8.0, (1.7495, 35.3)),
    (-73.913, 5.98, None),
    (0.0, 0.5, None),  # 15: stop
    (33.082, 2.88, (1.5927, 35.3)),
    (-68.298, 0.7, None),
    (-159.71, 1.0, (1.834, 37.2)),
    (13.505, 4.58, (1.56732, 42.8)),
    (-20.235, 1.15, None),  # 20
    (-15.707, 1.0, (1.834, 37.2)),
    (92.413, 0.15, None),
    (37.208, 4.78, (1.497, 81.5)),
    (-17.223, 0.15, None),
    (323.333, 1.2, (1.834, 37.2)),  # 25
    (20.255, 7.45, (1.497, 81.5)),
    (-32.065, 0.15, None),
    (-1491.679, 1.75, (1.80518, 25.4)),
    (-136.318, 52.69, None),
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
