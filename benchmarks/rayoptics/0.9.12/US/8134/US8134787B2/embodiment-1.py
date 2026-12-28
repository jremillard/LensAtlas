"""US8134787B2/embodiment-1: fisheye lens, 5 elements, 0.834 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.834 / 4  # the F-number is not given, and no result depends on it

ASPHERES = {  # surface: conic constant, A4, A6, A8
    3: (-233.398, -0.00076, -0.00013, 9.51e-06),
    4: (-0.71717, -0.00582, 0.018467, -0.00279),
    5: (-0.41233, 0.008581, 0.015174, -0.00375),
    6: (0.0, 0.019723, -0.00546, 0.0),
    8: (-1.92713, -0.01156, 0.024463, 0.0),
    9: (-1.10009, -0.1707, 0.1312, -0.02413),
    10: (-5.37519, -0.04309, 0.034263, 0.019061),
}

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (12.374, 0.8, (1.5168, 64.2)),  # 1
    (2.563, 2.426, None),
    (-17.403, 0.8, (1.52996, 55.8)),
    (1.203, 1.285, None),
    (4.429, 1.5, (1.58547, 29.9)),  # 5
    (-3.935, 0.555, None),
    (0.0, 0.1, None),  # 7: stop
    (1.841, 0.7, (1.58547, 29.9)),
    (0.451, 1.902, (1.52996, 55.8)),
    (-1.661, 0.7, None),  # 10
    (0.0, 0.5, (1.5168, 64.2)),
    (0.0, 0.566, None),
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
