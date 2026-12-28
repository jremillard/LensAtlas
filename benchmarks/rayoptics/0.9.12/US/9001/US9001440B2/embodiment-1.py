"""US9001440B2/embodiment-1: camera lens, 10 elements, 59.98 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 59.98 / 4  # the F-number is not given, and no result depends on it

ASPHERES = {  # surface: conic constant, A4, A6
    13: (0.0, 1.153e-05, 1.789e-08),
    15: (0.0, 2.341e-06, -1.22e-09),
}

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (307.298, 1.3, (1.6393, 44.9)),  # 1
    (26.439, 2.7, None),
    (26.256, 5.71, (1.788, 47.5)),
    (-122.512, 0.2, None),
    (27.689, 3.9, (1.8042, 46.5)),  # 5
    (61.838, 0.89, None),
    (3339.978, 1.2, (1.53172, 48.8)),
    (20.767, 5.79, None),
    (-27.912, 1.2, (1.60342, 38)),
    (25.103, 3.83, (1.497, 81.6)),  # 10
    (-287.27, 0.2, None),
    (43.279, 3.33, (1.61881, 63.8)),
    (-33.323, 1.0, None),
    (0.0, 2.0, None),  # 14: stop
    (-179.73, 1.2, (1.61881, 63.8)),  # 15
    (39.888, 11.21, None),
    (97.181, 5.06, (1.8042, 46.5)),
    (-46.032, 1.1, None),
    (-38.096, 1.2, (1.69895, 30)),
    (-77.091, 37.11, None),  # 20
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
