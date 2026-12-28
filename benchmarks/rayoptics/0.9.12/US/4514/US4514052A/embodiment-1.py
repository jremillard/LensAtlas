"""US4514052A/embodiment-1: camera lens, 7 elements, 100 mm, f/1.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 100 / 1.2

ASPHERES = {  # surface: conic constant, A4, A6, A8
    3: (0.0, -1.129681e-07, -1.817826e-11, 6.096011e-15),
}

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (83.157, 11.982, (1.7885, 45.68)),  # 1
    (281.998, 0.398, None),
    (79.065, 15.219, (1.744, 44.93)),
    (336.229, 5.667, (1.6398, 34.55)),
    (39.365, 16.0, None),  # 5
    (0.0, 17.501, None),  # 6: stop
    (-36.255, 3.779, (1.733, 28.24)),
    (258.131, 17.728, (1.7725, 49.77)),
    (-57.973, 0.29, None),
    (-356.298, 9.708, (1.7725, 49.77)),  # 10
    (-84.313, 0.29, None),
    (240.134, 6.213, (1.7725, 49.77)),
    (-323.023, 72.2422, None),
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
