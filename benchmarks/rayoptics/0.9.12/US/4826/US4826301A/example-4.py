"""US4826301A/example-4: telephoto lens, 7 elements, 135 mm, f/3.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 135 / 3.4

ASPHERES = {  # surface: conic constant, A4, A6, A8, A10
    7: (0.0, -5.88e-07, -1.588e-10, -2.038e-12, 2.54e-16),
}

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (50.67, 9.0, (1.62299, 58.2)),  # 1
    (-2495.01, 0.15, None),
    (92.46, 5.5, (1.62299, 60.7)),
    (-376.32, 1.71, None),
    (-195.53, 2.2, (1.80518, 25.4)),  # 5
    (133.01, 0.8, None),
    (30.44, 2.6, (1.58313, 59.4)),
    (26.23, 17.57, None),
    (0.0, 6.0, None),  # 9: stop
    (-93.04, 2.7, (1.7552, 27.5)),  # 10
    (-42.03, 1.39, (1.54072, 47.2)),
    (38.39, 19.8, None),
    (92.51, 5.3, (1.48749, 70.2)),
    (-68.92, 59.577, None),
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
