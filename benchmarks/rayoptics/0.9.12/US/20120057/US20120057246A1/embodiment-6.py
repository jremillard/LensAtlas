"""US20120057246A1/embodiment-6: zoom lens, 9 elements, 20.59 mm, f/3.54. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 20.59 / 3.54

ASPHERES = {  # surface: conic constant, A4, A6, A8
    16: (1.736655, 7.058302e-05, 2.07556e-07, 1.363424e-09),
}

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (43.963, 1.2, (1.7433, 49.2)),  # 1
    (14.414, 5.92, None),
    (-113.829, 1.2, (1.65844, 50.9)),
    (44.93, 0.22, None),
    (25.485, 2.36, (1.92286, 20.9)),  # 5
    (52.044, 20.389, None),
    (31.391, 2.39, (1.48749, 70.4)),
    (-29.962, 0.4, None),
    (16.36, 3.36, (1.70154, 41.1)),
    (-43.72, 0.67, (1.84666, 23.8)),  # 10
    (27.117, 2.1, None),
    (0.0, 2.892, None),  # 12: stop
    (-34.062, 0.9, (1.497, 81.6)),
    (34.062, 6.157, None),
    (40.498, 3.5, (1.58913, 61.1)),  # 15
    (-20.646, 1.75, None),
    (-21.829, 1.6, (1.60342, 38)),
    (-50.887, 21.677, None),
    (0.0, 2.0, (1.5168, 64.2)),
    (0.0, 1.0, None),  # 20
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
