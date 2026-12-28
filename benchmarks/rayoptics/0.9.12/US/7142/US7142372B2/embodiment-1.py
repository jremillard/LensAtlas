"""US7142372B2/embodiment-1: zoom lens, 4 elements, 10.55 mm, f/6.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 10.55 / 6.2

ASPHERES = {  # surface: conic constant, A4, A6, A8, A10
    1: (0.0, 0.0025518, 0.00036735, -8.1456e-05, 4.6306e-06),
    3: (0.0, -0.0077626, 0.0022192, -0.0015143, 0.0),
    4: (0.0, 0.044144, -0.0001121, 0.017043, 0.0),
    7: (0.0, 0.012601, -0.0023819, 0.00058418, -5.1456e-05),
}

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-8.722, 1.0, (1.49176, 57.4)),  # 1
    (5.028, 0.78, None),
    (1.693, 1.7, (1.43875, 95)),  # 3: stop
    (7.39, 8.94, None),
    (26.775, 0.6, (1.76182, 26.5)),  # 5
    (3.917, 1.65, (1.497, 81.6)),
    (-3.44, 0.5, None),
    (0.0, 0.5, (1.51633, 64.1)),
    (0.0, 0.4856, None),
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
