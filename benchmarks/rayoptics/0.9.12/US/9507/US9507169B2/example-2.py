"""US9507169B2/example-2: zoom lens, 16 elements, 18.37 to 102.85 mm, f/4.08 to 5.77. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15

POSITIONS = {  # focal length, F-number, d5, d14, d22, d25, d29
    1: (18.37, 4.08, 0.995, 16.8, 1.996, 7.189, 12.148),
    2: (43.54, 5.35, 14.956, 6.661, 3.728, 5.457, 22.737),
    3: (102.85, 5.77, 31.514, 1.5, 1.993, 7.193, 33.319),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, -1.4602e-05, 4.6684e-09, -2.5158e-10, 4.1103e-12),
    19: (0.0, -9.4353e-06, -4.3725e-07, 1.9649e-08, -1.5835e-10),
    20: (0.0, 3.5643e-05, -8.9345e-07, 3.0472e-08, -2.4468e-10),
    21: (0.0, -9.3916e-05, -1.6034e-07, -3.564e-09, 1.2227e-10),
    22: (0.0, 2.1261e-05, 2.768e-07, -1.0559e-08, 1.6059e-10),
}  # fmt: skip


def rows(d5, d14, d22, d25, d29):
    """Surfaces 1 to 31: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (117.627, 1.0, (1.9229, 20.88)),  # 1
        (58.712, 3.142, (1.6968, 55.46)),
        (313.996, 0.2, None),
        (46.877, 3.112, (1.7433, 49.22)),
        (199.423, d5, None),  # 5
        (42.203, 0.2, (1.5146, 49.96)),
        (47.968, 0.7, (1.9108, 35.25)),
        (13.443, 4.328, None),
        (-38.568, 0.7, (1.9108, 35.25)),
        (24.347, 0.2, None),  # 10
        (19.803, 4.134, (1.9229, 20.88)),
        (-29.52, 0.952, None),
        (-18.035, 0.699, (1.9108, 35.25)),
        (-74.883, d14, None),
        (0.0, 1.0, None),  # 15: stop
        (13.269, 6.558, (1.497, 81.61)),
        (-13.088, 0.7, (1.9108, 35.25)),
        (-510.94, 0.5, None),
        (25.182, 2.27, (1.4971, 81.56)),
        (-74.197, 0.819, None),  # 20
        (88.167, 5.523, (1.6226, 58.16)),
        (-15.692, d22, None),
        (98.558, 1.813, (1.9537, 32.32)),
        (-39.364, 0.7, (1.6968, 55.46)),
        (21.526, d25, None),  # 25
        (-12.098, 0.7, (1.881, 40.14)),
        (-30.336, 0.197, None),
        (197.89, 1.329, (1.618, 63.4)),
        (0.0, d29, None),
        (0.0, 2.0, (1.5168, 64.2)),  # 30
        (0.0, 1.0, None),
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
            sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, *terms],  # starts with r^2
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
