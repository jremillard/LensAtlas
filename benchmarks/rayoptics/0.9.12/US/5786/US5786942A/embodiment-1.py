"""US5786942A/embodiment-1: zoom lens, 10 elements, 29 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 29 / 4

ASPHERES = {  # surface: conic constant, A4, A6, A8, A10
    3: (-1.0, 6.66032e-06, 2.80034e-09, 1.09723e-11, -2.43096e-14),
}

ROWS = [  # radius (0 is flat), thickness, index
    (-900, 1.7, 1.60311),  # 1
    (20.698, 0.5, 1.5254),
    (17.567, 5.4, None),
    (28.98, 3.68, 1.84666),
    (41.2, 32.7, None),  # 5
    (105.52, 2.92, 1.72916),
    (-58.575, 0.1, None),
    (19.783, 5.08, 1.48749),
    (-128.547, 1.3, 1.81786),
    (64, 1.92, None),  # 10
    (0.0, 1.13, None),  # 11: stop
    (-263.618, 1.58, 1.80518),
    (-64.516, 1.3, 1.6968),
    (52.387, 15.39, None),
    (-993.485, 3.78, 1.72916),  # 15
    (-25.674, 1.43, None),
    (-16.202, 1.3, 1.80518),
    (-21.88, 36.69, None),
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
        sm.add_surface([radius, thickness, glass] if glass else [radius, thickness])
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
