"""US6104542A/embodiment-1: eyepiece, 5 elements, 25 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 25 / 4  # the F-number is not given, and no result depends on it

ASPHERES = {  # surface: conic constant, A4, A6, A8, A10
    7: (0.0, 7.6325e-07, -1.6586e-09, -1.7018e-12, 3.5023e-14),
}

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (257.17, 4.2, (1.79668, 45.4)),  # 1: stop
    (-35.73, 6.1, None),
    (-20.07, 4.3, (1.80518, 25.3)),
    (70.81, 4.9, (1.5168, 64.1)),
    (-32.81, 0.2, None),  # 5
    (80.51, 4.2, (1.713, 53.9)),
    (-47.07, 0.2, None),
    (37.08, 5.5, (1.7481, 52.3)),
    (616.07, 18.4819, None),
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
