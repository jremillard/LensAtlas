"""US7898744B2/example-7: camera lens, 14 elements, 57.6 mm, f/2.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 57.6 / 2.88

ASPHERES = {  # surface: conic constant, A4, A6, A8, A10
    2: (-0.4911, 4.7811e-06, 1.7785e-09, 3.096e-11, -7.178e-15),
}

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (99.7242, 1.3446, (1.834, 37.17)),  # 1
    (25.2586, 2.95, None),
    (162.499, 3.2654, (1.755, 52.32)),
    (-63.3696, 0.096, None),
    (37.5818, 1.5366, (1.84666, 23.78)),  # 5
    (27.4223, 3.4574, (1.883, 40.77)),
    (269.9034, 2.26762, None),
    (-204.9659, 1.1525, (1.804, 46.58)),
    (31.9916, 4.4699, None),
    (-26.4063, 1.2965, (1.6393, 44.89)),  # 10
    (38.5096, 7.4431, (1.883, 40.77)),
    (-28.3376, 11.02008, None),
    (0.0, 19.08376, None),  # 13: stop
    (88.2222, 3.4574, (1.43875, 94.97)),
    (-40.8526, 0.0978, None),  # 15
    (54.7952, 4.5139, (1.497, 81.61)),
    (-29.6922, 1.2485, (1.84666, 23.78)),
    (-63.2238, 1.91404, None),
    (-59.1213, 1.9208, (1.84666, 23.78)),
    (-32.4933, 0.5282, None),  # 20
    (-45.9203, 1.3446, (1.70154, 41.24)),
    (41.5215, 2.497, None),
    (-56.782, 2.8812, (1.6398, 34.47)),
    (-28.5627, 1.2485, None),
    (-18.5941, 1.3446, (1.64, 60.09)),  # 25
    (-26.864, 36.95, None),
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
