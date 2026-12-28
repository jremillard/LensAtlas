"""US6384987B1/embodiment-5: camera lens, 6 elements, 35 mm, f/2.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 35 / 2.1

ASPHERES = {  # surface: conic constant, A4, A6, A8
    11: (0.0, -1.36e-05, -2.943e-09, -5.972e-11),
}

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (150.164, 1.5, (1.52249, 59.8)),  # 1
    (18.754, 15.084, None),
    (28.785, 8.5, (1.7725, 49.6)),
    (-28.785, 1.4, (1.62004, 36.3)),
    (-351.552, 6.436, None),  # 5
    (0.0, 7.022, None),  # 6: stop
    (-17.954, 1.3, (1.72825, 28.5)),
    (89.751, 0.252, None),
    (144.336, 4.626, (1.804, 46.6)),
    (-26.316, 0.1, None),  # 10
    (-85.307, 3.187, (1.6691, 55.4)),
    (-27.79, 37.3917, None),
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
