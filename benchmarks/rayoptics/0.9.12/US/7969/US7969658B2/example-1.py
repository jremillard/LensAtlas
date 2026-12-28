"""US7969658B2/example-1: eyepiece, 3 elements, 24.916 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 24.916 / 4  # the F-number is not given, and no result depends on it

ASPHERES = {  # surface: conic constant, A4, A6, A8
    3: (-11.1683, 4.9071e-05, 1.8056e-06, -1.9065e-08),
    5: (-0.5995, -0.00015483, -5.2824e-06, -1.3779e-08),
    7: (-8.6058, -2.8539e-05, 3.9365e-07, 4.452e-10),
    8: (-1.8699, -0.00012667, 2.3649e-07, 5.2496e-09),
}

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 1.2, (1.51633, 64.14)),  # 1: stop
    (0.0, 3.2188, None),
    (-25.2482, 2.5, (1.52542, 55.78)),
    (-16.7195, 11.36153, None),
    (-5.8301, 1.8, (1.58423, 30.49)),  # 5
    (-21.052, 0.767, None),
    (20.0277, 5.5, (1.52542, 55.78)),
    (-9.1323, 0.7139, None),
    (0.0, 1.0, (1.51633, 64.14)),
    (0.0, 26.4537, None),  # 10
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
