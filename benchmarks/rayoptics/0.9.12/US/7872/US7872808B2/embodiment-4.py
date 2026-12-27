"""US7872808B2/embodiment-4: zoom lens, 8 elements, 5.13 to 36.94 mm, f/2.74 to 5.88. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8

POSITIONS = {  # focal length, F-number, d3, d7, d13, d15, d17
    1: (5.13, 2.74, 0.66, 22.63, 7.15, 1.86, 1.695302),
    2: (16.23, 4.03, 10.55, 6.06, 12.37, 5.0, 1.703463),
    3: (36.94, 5.88, 19.66, 1.54, 24.17, 5.56, 1.71058),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-0.665055, 2.04714e-06, 2.08825e-08, -7.93176e-11, -1.23823e-12),
    4: (0.0, 3.76401e-05, -5.36942e-07, -3.11164e-09, -4.2736e-11),
    5: (-0.149852, -3.17284e-04, 1.1548e-05, -5.3583e-09, -7.66093e-09),
    6: (0.0, -4.39203e-04, 1.00183e-05, 1.67216e-08, -2.19497e-09),
    7: (0.0, -4.17279e-04, 6.4747e-06, 2.13212e-08, -2.20793e-09),
    9: (0.153619, -5.27241e-04, -1.26186e-05, -6.35361e-07, 0.0),
    10: (-35.0862, 7.37124e-05, -5.06898e-06, -9.65442e-08, 0.0),
    14: (-6.21752, -5.72975e-04, -7.36094e-06, 5.41108e-07, -2.44148e-08),
    15: (0.0, -9.41787e-04, 2.03926e-06, 1.7726e-07, -1.32476e-08),
}  # fmt: skip


def rows(d3, d7, d13, d15, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (98.036, 2.42, (1.755, 71.5)),  # 1
        (-67.757, 0.05, (1.52415, 51.5)),
        (-81.87, d3, None),
        (-691.037, 0.8, (1.9873, 36.6)),
        (6.621, 1.79, None),  # 5
        (11.236, 1.93, (2.2326, 16.9)),
        (19.132, d7, None),
        (0.0, -0.6, None),  # 8: stop
        (5.816, 1.74, (1.56907, 71.3)),
        (-30.88, 0.1, None),  # 10
        (5.168, 1.03, (1.497, 81.5)),
        (6.392, 0.5, (1.80809, 22.8)),
        (3.651, d13, None),
        (15.329, 1.6, (1.864, 40.6)),
        (61.377, d15, None),  # 15
        (0.0, 1.0, (1.51633, 64.1)),
        (0.0, d17, None),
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
