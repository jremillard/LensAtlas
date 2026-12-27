"""US8917454B2/example-10: zoom lens, 4 elements, 6.93 to 19.61 mm, f/4.04 to 6.4. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5

POSITIONS = {  # focal length, F-number, d4, d9
    1: (6.93, 4.04, 17.6, 5.65),
    2: (19.61, 6.4, 2.11, 15.6),
}

ASPHERES = {  # surface: K, A3, A4, ... A12
    1: (-10.7725813, 5.4159306e-04, 1.7339757e-03, -6.099802e-04, 1.7556422e-04, -2.8809775e-05, -1.2776605e-07, 5.5496331e-07, -7.1751615e-09, -1.0151605e-08, 7.419975e-10),
    2: (-0.6871416, 7.8141215e-04, 2.08885e-03, -3.7479974e-04, 6.4412063e-05, 1.4662583e-05, -4.2093739e-07, -6.3369868e-07, -1.8019174e-08, 5.9897772e-09, 9.2005092e-10),
    3: (-2.5138605, 8.5908337e-04, -4.9829717e-04, 1.2280215e-04, 8.6042905e-05, -1.8449952e-05, -9.8939927e-07, -1.6917489e-07, 9.180531e-09, 3.4082925e-09, 1.0929858e-09),
    4: (-2.7838278, 1.2437535e-03, -2.0851099e-03, 7.7002748e-04, -3.3813418e-05, -3.8604711e-05, 7.804635e-07, 9.3036441e-07, 8.2650992e-09, -9.093486e-09, -3.7721171e-10),
    6: (-6.4012413, 4.0581539e-04, 3.823821e-03, 8.4014951e-05, -2.1893976e-04, -3.4424136e-05, 1.459622e-05, 7.3258615e-07, -4.339522e-07, 0.0, 0.0),
    8: (-11.0, 1.599391e-04, -3.8040535e-03, 1.8994052e-03, 1.3481431e-04, -4.0237313e-05, -2.2254511e-05, 1.7881481e-06, 9.5453392e-07, 0.0, 0.0),
    9: (-3.9559578, 9.6002711e-05, 4.4490487e-03, 6.3490152e-04, -1.648775e-04, 7.4347882e-06, 6.4436512e-06, 4.4774375e-06, -1.2626079e-06, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d9):
    """Surfaces 1 to 11: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (152.8403, 1.1, (1.53389, 56)),  # 1
        (5.6, 2.4, None),
        (6.7668, 1.67, (1.63355, 23.6)),
        (8.3088, d4, None),
        (0.0, 0.4, None),  # 5: stop
        (5.6005, 3.2, (1.53389, 56)),
        (-9.6914, 0.3, None),
        (-5.5986, 1.2, (1.63355, 23.6)),
        (-13.3968, d9, None),
        (0.0, 0.8, (1.5168, 64.2)),  # 10
        (0.0, 7.48, None),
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
                coefs=[0.0, 0.0, *terms],  # starts with r^1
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
