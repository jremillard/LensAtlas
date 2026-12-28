"""US6560042B2/embodiment-2: camera lens, 9 elements, 30.9 mm, f/1.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 30.9 / 1.8

ASPHERES = {  # surface: conic constant, A4, A6, A8
    15: (0.0, 1.985e-05, 3.239e-08, 4.715e-12),
}

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (78.098, 4.98, (1.72916, 54.7)),  # 1
    (6866.103, 0.1, None),
    (198.61, 1.67, (1.68893, 31.1)),
    (25.334, 5.03, None),
    (86.361, 1.2, (1.618, 63.4)),  # 5
    (23.386, 10.13, None),
    (34.941, 5.0, (1.801, 35)),
    (-131.56, 5.41, None),
    (-41.702, 1.7, (1.51742, 52.4)),
    (17.768, 9.2, (1.804, 46.6)),  # 10
    (-73.924, 0.7, None),
    (0.0, 5.79, None),  # 12: stop
    (-23.632, 1.69, (1.84666, 23.8)),
    (29.795, 5.06, (1.7275, 40.3)),
    (-54.008, 0.1, None),  # 15
    (523.668, 4.1, (1.7725, 49.6)),
    (-27.472, 37.1307, None),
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
