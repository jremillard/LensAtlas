"""US8953093B2/embodiment-1: camera lens, 8 elements, 51.5 mm, f/1.45. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 51.5 / 1.45

ASPHERES = {  # surface: conic constant, A4, A6, A8, A10
    5: (0.0, -1.02e-06, -1.4e-09, 1.13e-12, -1.33e-15),
    14: (-1.0388, 6.69e-06, -1.24e-09, 2.47e-11, -3.41e-15),
}

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (63.162, 6.056, (1.834805, 42.7)),  # 1
    (-235.242, 0.598, None),
    (-151.479, 1.3, (1.592703, 35.4)),
    (35, 2.0, None),
    (28.841, 7.657, (1.851348, 40.1)),  # 5
    (-198.594, 1.2, (1.61293, 37)),
    (25.666, 14.067, None),
    (0.0, 6.004, None),  # 8: stop
    (-22.734, 1.582, (1.64769, 33.8)),
    (26.722, 9.0, (1.883, 40.8)),  # 10
    (-56.939, 0.2, None),
    (222.462, 2.466, (1.71736, 29.5)),
    (34.696, 6.815, (1.801387, 45.4)),
    (-50.857, 35.998, None),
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
