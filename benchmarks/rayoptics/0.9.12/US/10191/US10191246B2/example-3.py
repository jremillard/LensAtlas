"""US10191246B2/example-3: zoom lens, 16 elements, 32.6 to 61.61 mm, f/4.12. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14

POSITIONS = {  # focal length, F-number, d3, d11, d21, d25, d30
    1: (32.6, 4.12, 0.6, 13.81, 2.05, 0.84, -0.001893),
    2: (44.82, 4.12, 7.73, 6.47, 3.61, 10.0, 0.003771),
    3: (61.61, 4.12, 22.25, 1.64, 4.89, 17.86, -0.012781),
}

ASPHERES = {  # surface: K, A4, A5, ... A16
    6: (-0.35524404, 1.9908898e-06, -2.6062407e-06, 4.5548026e-07, -2.6870994e-08, -6.6123735e-10, -1.0407282e-10, 3.7136485e-11, -7.5819443e-13, -2.7560204e-13, 1.7915198e-14, 1.5535538e-16, -4.0491705e-17, 9.0377196e-19),
    15: (-0.57603435, -4.1444177e-05, -3.4962935e-06, 7.933518e-07, 2.3356288e-08, -2.6435804e-08, 4.6300756e-09, -6.5923157e-10, 9.8840296e-11, -9.9292021e-12, 3.4605812e-13, 2.4889667e-14, -2.579707e-15, 6.4655099e-17),
    16: (-6.0000093, -3.1212912e-06, -3.5953566e-06, 6.626447e-07, 1.407121e-07, -4.5261023e-08, 3.7424065e-09, 1.1695103e-10, -2.3606319e-11, -1.4157985e-12, 2.8996848e-13, -1.0363258e-14, -1.0382578e-16, 7.1507559e-18),
    22: (-3.5818511, 1.8665106e-05, -1.3532126e-06, -5.6889112e-08, 6.7679696e-08, -8.2638203e-09, 2.9543302e-10, -2.4716584e-11, 6.9289839e-12, -4.7912538e-13, -1.6101652e-14, 3.3337263e-15, -1.4565723e-16, 2.1400512e-18),
    23: (-0.53698337, 2.5495141e-05, -2.4144079e-06, 1.3941892e-07, 7.5826871e-08, -1.7056634e-08, 1.4013598e-09, 5.9819221e-12, -8.8541863e-12, 1.3522051e-13, 8.4623037e-14, -8.1105175e-15, 2.987284e-16, -3.9917471e-18),
}  # fmt: skip


def rows(d3, d11, d21, d25, d30):
    """Surfaces 1 to 30: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (76.3938, 1.72, (1.80809, 22.76)),  # 1
        (52.6478, 7.8273, (1.816, 46.62)),
        (171.4707, d3, None),
        (78.2969, 1.35, (1.83481, 42.72)),
        (19.696, 0.4891, (1.51876, 54.04)),  # 5
        (17.6341, 12.2895, None),
        (-64.0293, 1.5001, (1.51633, 64.24)),
        (30.969, 5.8748, (1.85025, 30.05)),
        (-209.7921, 7.0952, None),
        (-39.8512, 1.1991, (1.691, 54.82)),  # 10
        (-99.9983, d11, None),
        (22.3114, 5.8954, (1.43875, 94.66)),
        (-48.0317, 1.8992, None),
        (0.0, 4.0228, None),  # 14: stop
        (-230.3199, 1.951, (1.6935, 53.2)),  # 15
        (330.6154, 2.7008, None),
        (0.0, 1.3023, (1.67003, 47.2)),
        (49.6665, 3.1738, None),
        (48.1815, 1.5708, (1.54814, 45.82)),
        (27.0037, 8.0406, (1.497, 81.54)),  # 20
        (-20.6656, d21, None),
        (103.8955, 3.6277, (1.68893, 31.08)),
        (46.2166, 13.4004, None),
        (-18.0464, 1.199, (1.84666, 23.78)),
        (-26.0713, d25, None),  # 25
        (-71.2852, 6.6206, (1.9165, 31.6)),
        (-33.7128, 1.52, (1.62374, 47.05)),
        (-48.8675, 26.1877, None),
        (0.0, 3.25, (1.5168, 64.2)),
        (0.0, d30, None),  # 30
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
