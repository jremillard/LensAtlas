"""US8773783B2/example-4: camera lens, 9 elements, 51.7 mm, f/1.41. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 51.7 / 1.41

ASPHERES = {  # surface: conic constant, A4, A6, A8, A10
    7: (0.0, -2.16382e-06, 8.47733e-09, -5.16134e-11, 3.3618e-13),
}

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (43.261, 4.18, (1.804, 46.6)),  # 1
    (149.853, 0.27, None),
    (33.837, 5.56, (1.59282, 68.6)),
    (68.85, 2.53, None),
    (68.154, 2.04, (1.69895, 30.1)),  # 5
    (22.44, 1.89, None),
    (34.639, 0.69, (1.75728, 16.1)),
    (43.364, 1.29, (1.6668, 33)),
    (28.154, 4.96, None),
    (0.0, 9.28, None),  # 10: stop
    (-15.623, 1.46, (1.80518, 25.4)),
    (-166.75, 7.09, (1.83481, 42.7)),
    (-24.619, 0.15, None),
    (-75.475, 2.61, (1.883, 40.8)),
    (-39.557, 0.15, None),  # 15
    (165.083, 4.76, (1.72916, 54.7)),
    (-60.207, 38.94, None),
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
