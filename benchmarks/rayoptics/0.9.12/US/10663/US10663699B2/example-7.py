"""US10663699B2/example-7: zoom lens, 24 elements, 8.101 to 187.285 mm, f/1.87 to 2.96. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 28

POSITIONS = {  # focal length, F-number, d12, d14, d24, d27
    1: (8.101, 1.87, 0.312, 0.404, 55.762, 10.141),
    2: (101.986, 1.88, 47.805, 7.341, 1.541, 9.932),
    3: (187.285, 2.96, 53.13, 6.725, 6.28, 0.484),
}

ASPHERES = {  # surface: K, A4, A5, ... A20
    13: (0.0214218, -2.9833793e-06, -6.7442489e-08, 2.1090643e-09, 3.1791583e-11, -9.6258785e-13, -2.8885881e-14, -1.0497818e-14, -8.2016972e-18, -7.1712084e-17, 8.8384808e-19, 8.9656089e-20, -4.8337589e-20, 5.8632033e-21, 7.0480705e-23, 5.9170039e-25, -1.6659233e-25, -5.2735367e-26),
    15: (0.2000144, 9.6211658e-06, -2.5037743e-07, -6.483602e-09, -3.779114e-10, 1.969652e-11, 2.155547e-12, 2.7697571e-14, -1.1451844e-14, -6.1469461e-16, -4.5064375e-17, 3.374675e-18, -7.2212346e-20, 3.4453709e-20, 1.0845204e-21, -2.8759702e-22, 4.0658695e-24, 3.747407e-25),
    30: (-0.03687883, 7.9541933e-07, -5.8088416e-09, -8.0706587e-10, 1.0052674e-10, -1.0008348e-12, -1.1099152e-13, 5.580137e-16, 3.0168631e-18, 1.9103486e-18, 6.9551257e-20, -4.6971275e-21, -6.8346595e-23, -1.2343289e-22, 8.6913973e-24, -5.1729026e-25, 7.1323992e-26, -2.3493981e-27),
}  # fmt: skip


def rows(d12, d14, d24, d27):
    """Surfaces 1 to 48: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-142.94074, 2.0, (1.8061, 33.27)),  # 1
        (225.87936, 3.0, None),
        (416.72918, 10.913, (1.43387, 95.18)),
        (-133.45497, 3.169, None),
        (339.76896, 8.592, (1.43387, 95.18)),  # 5
        (-201.42386, 9.169, None),
        (155.09101, 8.0, (1.43387, 95.18)),
        (-5180.26576, 0.12, None),
        (147.53075, 7.75, (1.55032, 75.5)),
        (-605.76353, 0.665, None),  # 10
        (66.44838, 4.625, (1.76385, 48.49)),
        (103.6255, d12, None),
        (54.3404, 2.81, (1.53996, 59.46)),
        (-25213.94112, d14, None),
        (695.71528, 0.85, (2.001, 29.13)),  # 15
        (15.26435, 5.0, None),
        (-40.7658, 0.8, (1.9165, 31.6)),
        (51.6804, 1.375, None),
        (-424.91757, 7.0, (1.89286, 20.36)),
        (-13.19305, 0.81, (1.8919, 37.13)),  # 20
        (-410.25599, 0.12, None),
        (42.45258, 3.76, (1.57135, 52.95)),
        (-42.62005, 0.8, (1.8485, 43.79)),
        (-59.77549, d24, None),
        (-31.32233, 0.785, (1.90525, 35.04)),  # 25
        (65.15042, 2.0, (1.95906, 17.47)),
        (-152.43376, d27, None),
        (0.0, 1.5, None),  # 28: stop
        (255.13296, 4.218, (1.76385, 48.49)),
        (-43.09868, 0.12, None),  # 30
        (61.76549, 6.26, (1.51633, 64.14)),
        (-34.97566, 1.2, (1.8485, 43.79)),
        (-429.81818, 34.625, None),
        (98.80951, 5.0, (1.57099, 50.8)),
        (-48.16741, 0.738, None),  # 35
        (37.43975, 5.376, (1.48749, 70.24)),
        (-58.56286, 0.8, (1.8919, 37.13)),
        (34.98199, 1.748, None),
        (76.25153, 6.133, (1.51633, 64.14)),
        (-20.50916, 0.8, (1.834, 37.21)),  # 40
        (-74.56292, 4.383, None),
        (137.83478, 4.409, (1.51633, 64.14)),
        (-36.05391, 0.2, None),
        (0.0, 1.0, (1.51633, 64.14)),
        (0.0, 5.778, None),  # 45
        (0.0, 33.0, (1.60859, 46.44)),
        (0.0, 13.2, (1.51633, 64.05)),
        (0.0, 4.696, None),
    ]


def build(table, epd):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = 1e10
    for number, (radius, thickness, glass) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, *(glass or ())])
        if number == STOP:
            sm.set_stop()
        if number in ASPHERES:
            conic, *terms = ASPHERES[number]
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, 0.0, *terms],  # starts with r^1
            )
    opm.update_model()
    return opm


def first_order(opm):
    return opm["analysis_results"]["parax_data"].fod


out = {}
for position, (focal, f_number, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number)
    out[f"f_{position}"] = first_order(lens).efl
print(json.dumps(out))
