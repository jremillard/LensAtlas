"""US10168507B2/example-4: camera lens, 9 elements, 48.52 mm, f/2.06. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 48.52 / 2.06

ASPHERES = {  # surface: conic constant, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16, A17, A18, A19, A20
    8: (0.0, 0.0, 3.8301909e-05, -3.6448618e-05, 1.0493217e-05, -1.0237599e-06, -6.022444e-08, 9.1608206e-09, 1.1092113e-09, 4.8097099e-12, -1.3618641e-11, -1.2798017e-12, -5.1088995e-14, 1.5255626e-14, 2.1919837e-15, 9.4267473e-17, -1.5217809e-17, -4.1178124e-18, 2.9826588e-19),
    9: (0.0, 0.0, 6.0101264e-05, -3.5495717e-05, 1.1205354e-05, -1.4431655e-06, 1.6798482e-09, 1.1491915e-08, 4.601869e-10, -6.2653422e-11, -1.1066471e-11, -2.7818743e-13, 3.6535628e-14, 1.3125767e-14, 2.0008474e-16, 1.3360421e-17, -8.9014757e-18, -1.0615509e-18, 9.9600882e-20),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (37.768, 4.1, (1.744, 44.9)),  # 1
    (-413.561, 0.61, None),
    (25.981, 3.64, (1.744, 44.9)),
    (47.487, 1.25, None),
    (0.0, 1.05, (1.6398, 34.5)),  # 5
    (16.956, 4.48, None),
    (0.0, 2.31, None),  # 7: stop
    (927.947, 3.31, (1.4971, 81.6)),
    (-26.222, 0.9, None),
    (-20.05, 2.01, (1.68893, 31.2)),  # 10
    (20.05, 5.62, (1.883, 39.2)),
    (-25.848, 1.8, None),
    (715.279, 0.9, (1.48749, 70.2)),
    (18.627, 9.73, None),
    (-164.932, 1.18, (1.54072, 47.2)),  # 15
    (24.218, 5.97, (1.72916, 54.7)),
    (-44.857, 20.28, None),
    (0.0, 2.85, (1.51742, 52.4)),
    (0.0, 1.1, None),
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, *terms],  # starts with r^1
            )
    opm.update_model()
    return opm


def first_order(opm):
    return opm["analysis_results"]["parax_data"].fod


lens = build()
out = {"f": first_order(lens).efl}
out["bf"] = first_order(lens).bfl
print(json.dumps(out))
