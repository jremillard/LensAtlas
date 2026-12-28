"""US8625209B2/example-1: camera lens, 10 elements, 40 mm, f/2.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 40 / 2.88

ASPHERES = {  # surface: conic constant, A4, A6, A8, A10
    6: (2.6658, -3.28165e-05, -1.03604e-07, 6.06737e-10, -5.08467e-12),
    9: (121.722, -3.31295e-05, 7.94669e-08, -2.33348e-09, 1.71099e-11),
}

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (24.6812, 6.0, (1.79504, 28.69)),  # 1
    (50.7289, 1.0, None),
    (52.2884, 2.0, (1.743997, 44.78)),
    (13.4073, 5.0, None),
    (-2376.0313, 1.5, (1.620411, 60.29)),  # 5
    (34.7824, 1.0, None),
    (28.2031, 3.0, (1.62299, 58.22)),
    (307.4304, 5.9024, None),
    (-149.4637, 5.0, (1.7725, 49.61)),
    (-12.4323, 2.0, (1.66446, 35.91)),  # 10
    (224.4871, 13.66598, None),
    (0.0, 2.0, None),  # 12: stop
    (-54.2954, 3.0, (1.5168, 64.12)),
    (-26.6795, 0.2717, None),
    (89.5597, 4.0, (1.49782, 82.56)),  # 15
    (-36.6907, 9.1262, None),
    (32.7548, 1.5, (1.75692, 31.59)),
    (22.7451, 2.5, None),
    (-253.5488, 3.5, (1.48749, 70.45)),
    (-51.9404, 39.0, None),  # 20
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
