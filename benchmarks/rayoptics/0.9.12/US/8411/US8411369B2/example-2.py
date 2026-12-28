"""US8411369B2/example-2: camera lens, 10 elements, 40 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 40 / 2.8

ASPHERES = {  # surface: conic constant, A4, A6, A8
    14: (-0.6037, 9.62328e-06, 9.25444e-09, 1.06569e-11),
}

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (38.64, 1.2, (1.62041, 60.29)),  # 1
    (14.6115, 4.088, None),
    (67.4515, 2.559, (1.7552, 27.51)),
    (-68.1015, 7.094, None),
    (29.5588, 4.303, (1.6228, 57.03)),  # 5
    (-24.8308, 0.174, None),
    (-48.5997, 1.2, (1.64769, 33.8)),
    (22.1617, 1.7, None),
    (0.0, 3.05, None),  # 9: stop
    (-13.943, 1.2, (1.64769, 33.8)),  # 10
    (36.8604, 4.373, (1.7, 48.08)),
    (-22.4714, 0.1, None),
    (81.7598, 3.741, (1.62041, 60.29)),
    (-22.1829, 1.0, None),
    (-86.3137, 1.2, (1.58887, 61.15)),  # 15
    (26.6709, 1.973, None),
    (-92.6459, 1.2, (1.59551, 39.22)),
    (71.2964, 0.1, None),
    (43.7866, 4.727, (1.744, 44.79)),
    (-42.6411, 42.1, None),  # 20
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
