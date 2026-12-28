"""US20130057972A1/embodiment-3: camera lens, 7 elements, 16.12 mm, f/2.47. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 16.12 / 2.47

ASPHERES = {  # surface: conic constant, A4, A6, A8
    4: (-1.0, 0.000173, 1.35e-06, -9.33e-09),
    14: (-1.0, 4.47e-05, 1.57e-07, 5.89e-09),
}

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (19.94, 1.3, (1.48749, 70.4)),  # 1
    (8.384, 2.63, None),
    (15.254, 1.2, (1.58313, 59)),
    (8.078, 2.14, None),
    (30.486, 1.2, (1.64769, 33.8)),  # 5
    (11.391, 2.75, (1.834, 37.3)),
    (82.868, 3.62, None),
    (0.0, 3.76, None),  # 8: stop
    (27.329, 3.1, (1.755, 52.3)),
    (-18.109, 2.34, None),  # 10
    (-29.051, 0.9, (1.84666, 23.8)),
    (29.051, 0.67, None),
    (102.394, 2.84, (1.75501, 51.2)),
    (-16.783, 19.12, None),
    (0.0, 2.92, (1.5168, 64.2)),  # 15
    (0.0, 0.52, None),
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
