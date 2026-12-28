"""US6529335B2/example-1: eyepiece, 4 elements, 14 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 14 / 4  # the F-number is not given, and no result depends on it

ASPHERES = {  # surface: conic constant, A4, A6, A8, A10
    1: (-1.0, -0.000167, 1.63e-06, 0.0, -3.82e-11),
}

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-120, 0.1, (1.552, 38.5)),  # 1: stop
    (-60, 1.5, (1.805, 25.4)),
    (14.9, 8.5, (1.589, 61.1)),
    (-14.9, 0.2, None),
    (16.5, 5.2, (1.589, 61.1)),  # 5
    (-56.7, 13.0041, None),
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
