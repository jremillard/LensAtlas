"""US6809875B2/embodiment-1: eyepiece, 3 elements, 13.33 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 13.33 / 4  # the F-number is not given, and no result depends on it

ASPHERES = {  # surface: conic constant, A4, A6, A8, A10
    1: (0.0, -0.0043146, 0.0, 0.0, 0.0),
    5: (0.0, 0.00013675, -8.6996e-06, 0.0, 0.0),
    6: (0.0, 2.7486e-05, 1.9162e-06, -1.1915e-07, 1.9133e-09),
}

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-8.5423, 2.1536, (1.58874, 30.49)),  # 1: stop
    (-13.4846, 0.5259, None),
    (38.485, 3.4437, (1.49445, 57.66)),
    (-7.545, 1.5645, None),
    (203.3223, 18.5223, (1.49445, 57.66)),  # 5
    (-13.2403, 2.1664, None),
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
