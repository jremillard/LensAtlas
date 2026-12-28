"""US7139129B2/example-1: camera lens, 7 elements, 10.64 mm, f/3.54. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 10.64 / 3.54

ASPHERES = {  # surface: conic constant, A4, A6, A8, A10
    1: (0.0, 0.00065827515, -1.9707352e-05, 2.7504984e-07, -1.8864547e-09),
    2: (0.0, 0.00052332489, -7.7608889e-06, -6.5727495e-07, 0.0),
    3: (0.0, 1.5198955e-05, 4.7645959e-06, -2.109283e-07, 0.0),
    10: (0.0, -0.00040606058, -5.054204e-05, -6.9204997e-06, 0.0),
    11: (0.0, 0.001767578, -6.9367389e-06, -1.0756071e-05, 0.0),
    12: (0.0, -0.00053378966, 4.0002221e-05, -1.5785796e-06, 0.0),
    13: (0.0, -0.00044715137, 6.0968912e-06, 1.1947368e-06, -7.4835983e-08),
}

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-40.214, 1.8, (1.53048, 55.72)),  # 1
    (6.703, 3.5, None),
    (11.18, 2.4, (1.62017, 24.01)),
    (23.002, 6.886, None),
    (0.0, 1.0, None),  # 5: stop
    (7.118, 3.5, (1.83481, 42.72)),
    (-12.681, 0.01, (1.514, 42.83)),
    (-12.681, 1.2, (1.80518, 25.46)),
    (8.691, 1.2, None),
    (5.234, 1.8, (1.53048, 55.72)),  # 10
    (6.338, 8.076, None),
    (19.777, 2.6, (1.53048, 55.72)),
    (-33.303, 3.106, None),
    (0.0, 1.0, (1.54426, 69.6)),
    (0.0, 1.0736, None),  # 15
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
print(json.dumps(out))
