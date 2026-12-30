"""US6011655A/embodiment-1: eyepiece, 4 elements, 15.06 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 15.06 / 4  # the F-number is not given, and no result depends on it

ASPHERES = {  # surface: conic constant, A4
    2: (-1.0, 2.6581e-05),
}

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (21.25, 5.92, (1.49175, 57.4)),  # 1: stop
    (-11.117, 0.91, None),
    (-10.503, 1.5, (1.58547, 29.9)),
    (26.766, 0.4, None),
    (29.109, 6.1, (1.49176, 57.4)),  # 5
    (-15.25, 0.5, None),
    (22.838, 3.5, (1.60311, 60.7)),
    (-43.779, 9.7049, None),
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
print(json.dumps(out))
