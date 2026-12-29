"""US6917479B2/embodiment-1: camera lens, 4 elements, 4.5 mm, f/2.82. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # the stop is 0.15 in front of it, no result depends on that
EPD = 4.5 / 2.82

ASPHERES = {  # surface: conic constant, A4, A6, A8, A10
    5: (0.0, 0.0160073, -0.00822184, 0.00125395, 0.0),
    6: (-5.182678, -0.0551418, 0.0150488, -0.00328615, 0.000255345),
    7: (0.0, -0.0491192, -0.0075578, 0.00238448, -0.000305757),
    8: (-1.85383, -0.0578054, 0.00250117, 0.000520886, -7.42182e-05),
}

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (4.504, 1.26, (1.806, 46.5)),  # 1: stop
    (-8.721, 0.47, None),
    (-2.5, 0.5, (1.847, 23.8)),
    (16.542, 0.17, None),
    (-13.967, 1.69, (1.743, 49.3)),  # 5
    (-2.093, 0.1, None),
    (2.572, 0.8, (1.525, 56.4)),
    (1.947, 1.39, None),
    (0.0, 0.5, (1.517, 64.2)),
    (0.0, 1.0, None),  # 10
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
