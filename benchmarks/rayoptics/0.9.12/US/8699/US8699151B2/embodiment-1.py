"""US8699151B2/embodiment-1: telephoto lens, 16 elements, 294 mm, f/2.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 24
EPD = 294 / 2.88

ASPHERES = {  # surface: conic constant, A4, A6
    17: (-3.34693, 5.79748e-07, 2.89688e-11),
    22: (-1.89878, 0.0, 0.0),
    23: (-1.77787, 0.0, 0.0),
}

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (209.873, 5.0, (1.5168, 64.2)),  # 1
    (130.945, 0.5, None),
    (100.587, 19.707, (1.497, 81.6)),
    (-407.748, 0.3, None),
    (127.811, 11.535, (1.497, 81.6)),  # 5
    (-3470.036, 2.7, None),
    (-372.417, 4.0, (1.5168, 64.2)),
    (67.774, 3.449, None),
    (85.849, 15.763, (1.497, 81.6)),
    (-303.004, 4.0, (1.8061, 33.3)),  # 10
    (303.004, 0.2, None),
    (102.623, 7.114, (1.84666, 23.8)),
    (406.606, 21.677, None),
    (0.0, 12.652, None),
    (345.746, 2.0, (1.84666, 23.8)),  # 15
    (66.823, 29.779, None),
    (92.929, 4.0, (1.58313, 59.5)),
    (1608.056, 5.0, None),
    (84.455, 1.7, (1.90366, 31.3)),
    (29.625, 6.684, (1.48749, 70.4)),  # 20
    (-416.181, 4.395, None),
    (-81.133, 2.0, (1.58313, 59.5)),
    (45.256, 5.783, None),
    (0.0, 8.748, None),  # 24: stop
    (120.487, 1.9, (1.84666, 23.8)),  # 25
    (36.921, 8.887, (1.8061, 33.3)),
    (-161.596, 16.221, None),
    (258.217, 7.846, (1.80518, 25.5)),
    (-66.637, 6.629, None),
    (-72.972, 1.6, (1.8042, 46.5)),  # 30
    (916.012, 8.232, None),
    (0.0, 2.0, (1.5168, 64.2)),
    (0.0, 8.0, None),
    (0.0, 39.8, None),
    (0.0, 2.2, (1.5168, 64.2)),  # 35
    (0.0, 1.0, None),
    (0.0, 1.0, (1.5168, 64.2)),
    (0.0, 1.0, None),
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
