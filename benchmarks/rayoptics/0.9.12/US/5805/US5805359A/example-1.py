"""US5805359A/example-1: camera lens, 8 elements, 28.25 mm, f/2.85. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 28.25 / 2.85

ASPHERES = {  # surface: conic constant, A4, A6, A8, A10
    3: (0.0, -2.0326e-05, -9.7541e-08, 1.8268e-10, -1.9504e-12),
    13: (0.0208, -5.3251e-05, 1.068e-06, -1.0632e-08, 4.8187e-11),
}

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (45.7477, 2.0, (1.52249, 59.79)),  # 1
    (20.2273, 13.505, None),
    (31.8802, 2.2, (1.7725, 49.6)),
    (17.356, 0.626, None),
    (17.947, 5.0, (1.7725, 49.6)),  # 5
    (-18.0589, 0.85, (1.58267, 46.33)),
    (61.2202, 3.461, None),
    (0.0, 3.46, None),  # 8: stop
    (-175.6281, 2.0, (1.623645, 36.54)),
    (30.8634, 5.362, (1.744, 44.79)),  # 10
    (-10.2656, 2.749, (1.80518, 25.48)),
    (-21.9822, 12.771, None),
    (-12.5639, 1.65, (1.48749, 70.21)),
    (-28.6432, 9.8703, None),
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
