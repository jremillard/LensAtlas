"""US20130235467A1/embodiment-1: fisheye lens, 7 elements, 10.33 mm, f/3.64. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 10.33 / 3.64

ASPHERES = {  # surface: conic constant, A4, A6
    10: (0.0, 8.556577e-05, 1.478136e-06),
}

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (31.231, 1.0, (1.618, 63.4)),  # 1
    (8, 4.6, None),
    (15.601, 0.6, (1.72916, 54.7)),
    (5.896, 2.07, None),
    (11.044, 3.36, (1.6727, 32.2)),  # 5
    (-6.559, 0.7, (1.8045, 39.6)),
    (37.781, 2.0, None),
    (0.0, 2.0, None),  # 8: stop
    (54.473, 3.5, (1.58913, 61.1)),
    (-8.703, 1.21, None),  # 10
    (-107.312, 3.5, (1.59349, 67)),
    (-7.6, 1.4, (1.84666, 23.8)),
    (-15.743, 21.76, None),
    (0.0, 2.0, (1.5168, 64.2)),
    (0.0, 0.5, None),  # 15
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
