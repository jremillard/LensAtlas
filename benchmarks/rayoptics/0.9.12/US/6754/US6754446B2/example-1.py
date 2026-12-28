"""US6754446B2/example-1: zoom lens, 10 elements, 32.6 mm, f/3.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 32.6 / 3.6

ASPHERES = {  # surface: conic constant, A4, A6, A8, A10
    11: (0.0, 0.00031266911, -8.5896693e-06, 4.397671e-07, -1.1105729e-08),
    13: (0.0, 0.00022986931, -7.4720324e-06, 4.2427446e-07, -1.1260356e-08),
    20: (0.0, -0.0010354297, 6.5329318e-05, -2.6241772e-06, -8.7823013e-09),
    21: (0.0, 0.00068501565, 0.00010044586, -3.3745791e-07, 0.0),
}

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (42.976, 0.8, (1.84666, 23.82)),  # 1
    (22.43, 4.593, None),
    (0.0, 17.6, (1.84666, 23.82)),
    (0.0, 0.1, None),
    (38.72, 4.273, (1.4931, 83.58)),  # 5
    (-39.273, 0.1, None),
    (19.687, 3.169, (1.48749, 70.44)),
    (97.433, 14.933, None),
    (-401.97, 0.8, (1.805, 40.97)),
    (11.754, 2.415, None),  # 10
    (-10.345, 0.8, (1.7545, 51.57)),
    (8.268, 2.183, (1.84666, 23.82)),
    (-128.925, 0.5, None),
    (0.0, 1.0, None),  # 14: stop
    (11.027, 2.764, (1.58144, 40.89)),  # 15
    (-9.008, 0.8, (1.84666, 23.82)),
    (-39.341, 0.8, None),
    (5.711, 4.656, (1.51823, 58.9)),
    (-25.611, 1.37, None),
    (-9.984, 1.0, (1.84666, 23.82)),  # 20
    (52.924, 5.238, None),
    (0.0, 1.0, (1.84666, 64.2)),
    (0.0, 6.0427, None),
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
