"""US7068429B1/embodiment-1: camera lens, 10 elements, 6.35 mm, f/3.63. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 6.35 / 3.63

ASPHERES = {  # surface: conic constant, A4, A6, A8, A10
    15: (-0.1903279, 6.6954749e-05, 2.9300223e-06, 7.4788973e-07, -5.0481388e-09),
    16: (0.0034934, 0.0003732386, 9.4279759e-06, 2.2432608e-07, 1.1208807e-08),
    20: (0.0707123999999999, 0.00010623578, -4.7518657e-06, 1.5313145e-07, 9.5552489e-09),
    21: (-0.4372074, 0.00041474356, -1.1474039e-05, 4.8270807e-07, -1.8943477e-08),
}

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (29.0148, 0.85, (1.92286, 20.9)),  # 1
    (13.0772, 3.04, None),
    (0.0, 11.0, (1.83481, 42.7)),
    (0.0, 0.1, None),
    (22.3889, 3.12, (1.72916, 54.7)),  # 5
    (-33.8422, 0.1, None),
    (19.5591, 2.04, (1.72916, 54.7)),
    (34.3361, 1.0, None),
    (-20.6119, 0.65, (1.7725, 49.6)),
    (7.1771, 1.2, None),  # 10
    (-18.0172, 0.61, (1.51742, 52.4)),
    (6.6697, 1.77, (1.84666, 23.8)),
    (36.3807, 9.41, None),
    (0.0, 0.5, None),  # 14: stop
    (8.4868, 1.7, (1.50842, 56.4)),  # 15
    (-49.7302, 4.87, None),
    (8.2163, 0.84, (1.92286, 18.9)),
    (5, 2.95, (1.48749, 70.2)),
    (-15.1293, 2.63, None),
    (-22.3944, 1.1, (1.56865, 58.6)),  # 20
    (-1077530.8, 6.92, None),
    (0.0, 1.0, (1.5168, 64.2)),
    (0.0, 0.0088, None),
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
