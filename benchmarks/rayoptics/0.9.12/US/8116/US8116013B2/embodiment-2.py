"""US8116013B2/embodiment-2: fisheye lens, 5 elements, 1.803 mm, f/2.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.803 / 2.4

ASPHERES = {  # surface: conic constant, A4, A6, A8, A10
    1: (-1050.0, 0.000114, 1.35e-07, 0.0, 0.0),
    2: (-1.51, 0.0026, 0.000548, 6.5e-06, -9.26e-08),
    3: (0.0, -0.0196, -0.000519, 0.0, 0.0),
    4: (-1.36, 0.00308, -0.000821, -0.000616, 0.0),
}

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (19.231, 1.0, (1.49154, 57.8)),  # 1
    (3.203, 3.752, None),
    (-161.902, 1.0, (1.53046, 55.8)),
    (1.866, 0.765, None),
    (7.24, 1.805, (1.834, 37.2)),  # 5
    (-3.899, 0.365, None),
    (0.0, 0.5, None),  # 7: stop
    (8.247, 1.0, (1.92286, 18.9)),
    (1.917, 2.307, (1.8061, 40.9)),
    (-4.713, 1.285, None),  # 10
    (0.0, 1.0, (1.53046, 55.8)),
    (0.0, 0.975, None),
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
