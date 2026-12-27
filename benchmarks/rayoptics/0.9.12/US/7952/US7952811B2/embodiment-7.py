"""US7952811B2/embodiment-7: zoom lens, 6 elements, 3.71 to 14.1 mm, f/2.89 to 5.83. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5

POSITIONS = {  # focal length, F-number, d4, d10, d12
    1: (3.71, 2.89, 15.179, 4.014, 1.9),
    2: (7.22, 3.8, 5.27, 7.717, 2.374),
    3: (14.1, 5.83, 0.826, 16.597, 1.9),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 1.59884e-04, -3.72197e-06, 7.91757e-08, -6.20424e-10),
    2: (-0.812109, -2.81792e-04, 5.87018e-05, -2.39167e-06, 4.42154e-08),
    3: (2.10615, -6.55595e-04, 2.96301e-05, -1.37344e-06, 6.73062e-09),
    4: (12.0906, -4.78671e-04, 2.28519e-05, -1.42379e-06, 1.259e-08),
    6: (0.0, -1.87629e-03, -1.24179e-04, 6.58784e-06, -1.88322e-06),
    7: (0.0, -2.42967e-04, -1.7379e-04, 2.38709e-05, -3.4637e-06),
    11: (0.0, 1.75855e-03, -1.22088e-04, 5.57392e-06, -1.26236e-07),
    12: (0.0, 3.05623e-03, -1.77526e-04, 6.43656e-06, -1.28821e-07),
}  # fmt: skip


def rows(d4, d10, d12):
    """Surfaces 1 to 16: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (0.0, 1.005, (1.85135, 40.1)),  # 1
        (5.43, 2.422, None),
        (10.253, 2.073, (2.00178, 19.3)),
        (20.11, d4, None),
        (0.0, 0.0, None),  # 5: stop
        (6.267, 2.107, (1.62263, 58.2)),
        (-10.967, 0.1, None),
        (12.578, 1.293, (1.883, 40.8)),
        (-6.283, 0.4, (1.69895, 30.1)),
        (3.745, d10, None),  # 10
        (17.651, 1.787, (1.61881, 63.9)),
        (-18.654, d12, None),
        (0.0, 0.3, (1.51872, 64.2)),
        (0.0, 0.72, None),
        (0.0, 0.5, (1.51872, 64.2)),  # 15
        (0.0, 0.6, None),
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
