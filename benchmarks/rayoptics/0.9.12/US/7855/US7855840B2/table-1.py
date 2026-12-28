"""US7855840B2/table-1: projection lens, 10 elements, 16.9 mm, f/1.49. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
OBJECT_DISTANCE = 1800
STOP = 10
EPD = 16.9 / 1.49

ASPHERES = {  # surface: conic constant, A4, A6, A8, A10
    3: (0.0, 2.06533e-06, -4.51412e-08, 0.0, 0.0),
    4: (-0.51432, -1.10028e-05, -8.14152e-08, -1.18979e-12, -7.39028e-15),
    11: (0.724569, -3.98807e-05, -9.86541e-08, 2.34401e-10, 0.0),
}

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (125.905, 1.8, (1.6968, 55.46)),  # 1
    (20.354, 2.8, None),
    (21.5, 2.2, (1.53116, 56.05)),
    (15.924, 19.453, None),
    (48.698, 2.4, (1.80518, 25.46)),  # 5
    (99.185, 10.479, None),
    (29.785, 9.5, (1.744, 44.9)),
    (-28.405, 1.3, (1.8061, 33.27)),
    (-160.096, 13.425, None),
    (0.0, 2.0, None),  # 10: stop
    (-41.932, 1.4, (1.834, 37.34)),
    (279.293, 2.471, None),
    (-18.688, 1.3, (1.80518, 25.46)),
    (62.475, 6.3, (1.48749, 70.44)),
    (-21.319, 0.2, None),  # 15
    (-491.272, 6.876, (1.6968, 55.46)),
    (-23.102, 1.0, None),
    (37.982, 5.4, (1.58913, 61.25)),
    (-153.553, 6.0, None),
    (0.0, 25.75, (1.5168, 64.2)),  # 20
    (0.0, 3.35, None),
]


def build():
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = OBJECT_DISTANCE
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
out["bf"] = first_order(lens).img_dist  # for the object at its distance
print(json.dumps(out))
