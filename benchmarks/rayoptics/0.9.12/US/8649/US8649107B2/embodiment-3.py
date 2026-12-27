"""US8649107B2/embodiment-3: zoom lens, 7 elements, 18.53 to 34.9 mm, f/4.09 to 5.78. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5  # not given in the patent

POSITIONS = {  # focal length, F-number, d4, d10, d12
    1: (18.53, 4.09, 17.007, 7.782, 0.785),
    2: (24.98, 4.76, 8.911, 7.942, 5.278),
    3: (34.9, 5.78, 2.2, 8.188, 12.007),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -3.48453e-05, 3.61208e-07, -1.8406e-09, 3.38051e-12),
    2: (-0.79419, 5.91181e-06, 4.57702e-07, 4.80698e-10, -6.12636e-12),
    6: (0.0, 7.73077e-06, -6.05649e-06, 3.39452e-07, -9.58423e-09),
    7: (0.0, 9.41928e-05, -7.03857e-06, 4.56416e-07, -1.2778e-08),
    11: (0.0, -2.13388e-04, -1.70146e-06, -2.08982e-08, -8.01664e-10),
}  # fmt: skip


def rows(d4, d10, d12):
    """Surfaces 1 to 14: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (36.716, 1.0, (1.85135, 40.1038)),  # 1
        (12.5, 4.445, None),
        (15.178, 1.413, (2.0027, 19.3166)),
        (18.853, d4, None),
        (0.0, 0.6, None),  # 5: stop
        (11.893, 1.262, (1.61881, 63.8544)),
        (37.196, 2.687, None),
        (75.299, 2.42, (1.83481, 42.72)),
        (-8.298, 1.4, (1.7552, 27.53)),
        (-65.98, d10, None),  # 10
        (-13.5, 0.7, (1.6968, 55.4588)),
        (-173.166, d12, None),
        (-21723.8, 3.0, (1.7433, 49.2208)),
        (-36.836, 12.5, None),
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
