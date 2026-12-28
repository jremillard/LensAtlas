"""US6930839B2/example-2: camera lens, 6 elements, 5.6 mm, f/2.95. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 5.6 / 2.95

ASPHERES = {  # surface: conic constant, A4, A6, A8, A10
    1: (0.0, -6.3439e-05, 6.8501e-06, -6.6696e-08, -1.7038e-10),
    2: (0.0, -0.00047028, 6.9477e-07, 6.6535e-07, -1.58e-08),
    6: (0.0, 0.00059417, 4.6685e-05, -7.7214e-06, 3.9203e-07),
    7: (0.0, 0.0012314, 8.0651e-05, -1.0222e-05, 5.547e-07),
    12: (0.0, -0.00059528, -1.0325e-05, -1.417e-07, -3.1345e-07),
    13: (0.0, -0.00055636, 0.00013842, -2.0578e-05, 3.6116e-07),
}

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-24, 1.2, (1.4931, 83.58)),  # 1
    (8.123, 20.351, None),
    (6.991, 2.638, (1.72375, 52.66)),
    (-34.74, 0.9, None),
    (0.0, 1.0, None),  # 5: stop
    (-9.988, 0.8, (1.84666, 23.82)),
    (247.216, 6.049, None),
    (16.911, 1.806, (1.77436, 48.39)),
    (-46.007, 0.8, None),
    (9.008, 0.8, (1.84666, 23.82)),  # 10
    (4.749, 0.301, None),
    (5.048, 3.555, (1.5251, 56.38)),
    (21.908, 0.8, None),
    (0.0, 2.0, (1.5168, 64.2)),
    (0.0, 0.9981, None),  # 15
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
