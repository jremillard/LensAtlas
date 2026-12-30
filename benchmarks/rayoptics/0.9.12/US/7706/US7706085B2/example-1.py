"""US7706085B2/example-1: camera lens, 5 elements, 25.38 mm, f/2.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 25.38 / 2.9

ASPHERES = {  # surface: conic constant, A4, A6, A8, A10
    9: (-999.0134, -1.752e-05, 5.9396e-08, -1.9307e-09, 1.1985e-12),
    10: (-0.4098, 3.1377e-06, 2.1734e-08, -5.7979e-10, -1.2876e-11),
}

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (17.064, 2.8, (1.8061, 33.27)),  # 1
    (36.465, 0.13, None),
    (16.356, 0.95, (1.6968, 55.53)),
    (7.966, 5.57, None),
    (0.0, 7.7, None),  # 5: stop
    (-10.584, 0.83, (1.7552, 27.51)),
    (84.666, 3.36, (1.6968, 55.53)),
    (-16.611, 0.15, None),
    (670.61, 4.2, (1.7425, 49.3)),
    (-13.77, 29.75, None),  # 10
    (0.0, 4.57, (1.51633, 64.14)),
    (0.0, 1.06, None),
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
