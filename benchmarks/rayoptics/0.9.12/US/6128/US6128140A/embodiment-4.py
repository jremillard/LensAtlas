"""US6128140A/embodiment-4: zoom lens, 14 elements, 45.02 mm, f/4.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16
EPD = 45.02 / 4.5

ASPHERES = {  # surface: conic constant, A4, A6, A8
    6: (-1.0, 1.909e-05, -4.356e-08, 1e-10),
    25: (-1.0, -4.099e-05, -5.54e-08, -3.626e-10),
}

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (445.92, 1.8, (1.84666, 23.8)),  # 1
    (81.224, 5.75, (1.7725, 49.6)),
    (-2385.674, 0.1, None),
    (47.974, 4.73, (1.7725, 49.6)),
    (128.252, 12.2, None),  # 5
    (159.75, 0.3, (1.5263, 51.1)),
    (102, 1.3, (1.83481, 42.7)),
    (14.372, 5.73, None),
    (-40.949, 4.85, (1.51742, 52.4)),
    (-16.57, 1.2, (1.83481, 42.7)),  # 10
    (-234, 0.11, None),
    (52.969, 4.23, (1.84666, 23.8)),
    (-26.25, 0.23, None),
    (-23.44, 1.2, (1.804, 46.6)),
    (-354.6, 6.58, None),  # 15
    (0.0, 1.2, None),  # 16: stop
    (37.78, 4.52, (1.618, 63.4)),
    (-46.694, 0.1, None),
    (21.73, 4.4, (1.48749, 70.2)),
    (600, 2.5, None),  # 20
    (-38.754, 1.2, (1.84666, 23.8)),
    (90.467, 4.02, None),
    (42.227, 5.0, (1.60311, 60.7)),
    (-24.14, 0.1, None),
    (-376.147, 2.0, (1.75041, 45.4)),  # 25
    (35, 55.08, None),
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
