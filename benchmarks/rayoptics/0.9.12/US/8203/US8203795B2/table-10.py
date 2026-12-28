"""US8203795B2/table-10: camera lens, 12 elements, 59.3 mm, f/2.86. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 59.3 / 2.86

ASPHERES = {  # surface: conic constant, A4, A6
    4: (0.0, -1.4452e-06, -2.54447e-09),
}

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (61.558, 1.1, (1.84666, 23.8)),  # 1
    (24.298, 6.0, (1.6178, 63.4)),
    (-177.589, 0.1, None),
    (29.064, 3.85, (1.73968, 49)),
    (965.867, 2.0, None),  # 5
    (0.0, 1.0, (1.56883, 56)),
    (18.094, 3.22, None),
    (-70.118, 1.0, (1.5168, 64.2)),
    (17.623, 2.9, (1.84666, 23.8)),
    (31.254, 10.94, None),  # 10
    (45.769, 1.39, (1.84666, 23.8)),
    (68.03, 0.98, None),
    (134.285, 1.78, (1.497, 81.6)),
    (-134.285, 1.5, None),
    (0.0, 22.0052, None),  # 15: stop
    (-244.231, 1.0, (1.84666, 23.8)),
    (37.427, 5.22, (1.6968, 55.5)),
    (-47.2, 0.1, None),
    (54.936, 3.6, (1.7725, 49.6)),
    (-295.683, 11.7148, None),  # 20
    (-72.217, 1.5, (1.48749, 70.4)),
    (72.217, 19.3, None),
    (0.0, 2.8, (1.5168, 64.2)),
    (0.0, 1.0, None),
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
