"""US9013804B2/example-6: zoom lens, 5 elements, 6.98 to 17.46 mm, f/3.78 to 5.36. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5

POSITIONS = {  # focal length, F-number, d4, d11
    1: (6.98, 3.78, 18.93, 7.15),
    2: (17.46, 5.36, 2.14, 16.11),
}

ASPHERES = {  # surface: K, A3, A4, ... A12
    1: (-9.2887989, 1.628794e-03, -4.745296e-05, 1.1755249e-04, 1.9422153e-05, -1.5516605e-05, -1.4754109e-06, 7.9623258e-07, 1.6250531e-08, -1.9647187e-08, 1.3596803e-09),
    2: (-0.0108931, -5.8999567e-04, 2.6010706e-03, -1.1308833e-03, 4.0680354e-04, -6.8565948e-05, -2.38781e-06, 6.394233e-07, 7.1888402e-08, 1.873258e-08, -4.4628017e-09),
    4: (-0.8212634, 5.1911616e-04, -1.153769e-03, 4.6962356e-04, -1.2827259e-04, 2.5428959e-06, 3.9792304e-06, -1.538052e-07, -4.7246403e-08, -1.0819779e-08, 1.8995465e-09),
    6: (-5.7572781, -8.5849468e-04, 4.2567912e-03, -1.2529886e-03, 2.8294683e-04, 3.5036201e-05, -8.8645669e-06, -1.2323461e-05, 2.9063265e-06, 0.0, 0.0),
    8: (7.7647374, 1.767563e-03, -1.2252367e-03, 9.3016346e-04, -4.1727373e-04, -1.2996952e-04, 1.4570534e-05, 3.7439221e-05, -7.6387882e-06, 0.0, 0.0),
    9: (-1.9824323, 1.6312593e-03, 1.2272709e-03, 3.6569146e-04, -5.0219724e-04, -4.6808797e-05, 2.6032284e-05, 1.9773236e-05, -2.522005e-06, 0.0, 0.0),
    10: (-1.8351873, 7.3299276e-04, -7.6002029e-05, -4.7375648e-04, -1.9964059e-05, -2.650441e-05, -1.3389795e-05, -1.0839105e-06, 5.1067078e-06, 0.0, 0.0),
    11: (-2.9979701, 3.7594895e-04, -1.4980151e-03, -1.4525148e-04, -1.9799251e-05, -2.6742588e-05, -3.0518227e-06, 1.8157633e-06, 1.3713245e-06, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d11):
    """Surfaces 1 to 13: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (243.8096, 1.5, (1.53389, 56)),  # 1
        (5.6005, 2.6, None),
        (13.8868, 2.2, (1.63355, 23.6)),
        (27.4239, d4, None),
        (0.0, 0.63, None),  # 5: stop
        (6.019, 1.92, (1.53389, 56)),
        (-14.4817, 0.15, None),
        (49.1312, 1.16, (1.63355, 23.6)),
        (7.3371, 3.2, None),
        (-7.6769, 1.32, (1.53389, 56)),  # 10
        (-5.6819, d11, None),
        (0.0, 0.8, (1.5168, 64.2)),
        (0.0, 5.33, None),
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
