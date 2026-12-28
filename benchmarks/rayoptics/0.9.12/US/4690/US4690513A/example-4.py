"""US4690513A/example-4: camera lens, 16 elements, 36.3 mm, f/3.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 26
EPD = 36.3 / 3.5

ASPHERES = {  # surface: conic constant, A4, A6, A8
    25: (0.0, 3.47542e-06, -2.65147e-08, -2.38004e-10),
}

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (271.05, 2.0, (1.80518, 25.4)),  # 1
    (58, 7.0, (1.6516, 58.6)),
    (-169.66, 0.1, None),
    (43.51, 4.3, (1.6968, 55.5)),
    (135.45, 0.69, None),  # 5
    (90.9, 1.2, (1.883, 40.8)),
    (18.99, 5.5, None),
    (-34.57, 1.0, (1.883, 40.8)),
    (82, 1.65, None),
    (47.23, 4.36, (1.84666, 23.9)),  # 10
    (-36.75, 0.87, None),
    (-25.35, 1.0, (1.7725, 49.6)),
    (-90.17, 23.35, None),
    (37.74, 3.0, (1.48749, 70.1)),
    (269.82, 0.1, None),  # 15
    (37.17, 3.2, (1.617, 62.8)),
    (223.56, 0.1, None),
    (27.96, 2.9, (1.48749, 70.1)),
    (65.93, 0.1, None),
    (22.92, 4.9, (1.497, 81.6)),  # 20
    (-120.94, 6.67, (1.834, 37.2)),
    (13.73, 2.54, None),
    (24.14, 3.5, (1.58267, 46.4)),
    (-70.61, 1.0, (1.84666, 23.9)),
    (-91.52, 0.28, None),  # 25
    (0.0, 3.97, None),  # 26: stop
    (-31.42, 1.2, (1.762, 40.1)),
    (-660.35, 4.5, (1.48749, 70.1)),
    (-24.34, 42.1249, None),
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
