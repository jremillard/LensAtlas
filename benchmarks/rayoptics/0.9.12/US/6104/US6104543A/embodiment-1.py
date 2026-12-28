"""US6104543A/embodiment-1: eyepiece, 4 elements, 10.68 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 10.68 / 4  # the F-number is not given, and no result depends on it

ASPHERES = {  # surface: conic constant, A4, A6, A8
    4: (0.0, -0.0001701, 2.509e-06, -6.733e-08),
    6: (0.0, 0.0008816, -3.555e-05, 7.165e-07),
}

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (23.552, 1.0, (1.78472, 25.7)),  # 1: stop
    (10.021, 5.9, (1.58913, 61.2)),
    (-11.576, 0.5, None),
    (8.291, 3.0, (1.49176, 57.4)),
    (9.687, 9.62, None),  # 5
    (9.793, 3.2, (1.49176, 57.4)),
    (7.272, -3.01, None),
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
