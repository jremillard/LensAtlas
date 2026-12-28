"""US20140071331A1/embodiment-4: camera lens, 8 elements, 51.5 mm, f/1.45. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 51.5 / 1.45

ASPHERES = {  # surface: conic constant, A4, A6, A8, A10
    5: (0.0, -1.05e-06, -6.57e-10, -1.73e-12, 4.21e-15),
    14: (-1.6554, 5.1e-06, -9.77e-10, 2.06e-11, -8.11e-15),
}

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (60.388, 6.04, (1.834805, 42.7)),  # 1
    (-214.645, 0.37, None),
    (-156.603, 1.3, (1.592703, 35.5)),
    (35, 3.0, None),
    (28.547, 7.17, (1.851348, 40.1)),  # 5
    (-503.384, 1.2, (1.61293, 37)),
    (25.007, 14.509, None),
    (0.0, 6.333, None),  # 8: stop
    (-21.841, 2.8, (1.64769, 33.8)),
    (30.673, 7.94, (1.883, 40.8)),  # 10
    (-47.908, 0.2, None),
    (247.339, 2.13, (1.69895, 30.1)),
    (38.671, 7.0, (1.768015, 49.2)),
    (-50.305, 36.098, None),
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
