"""Wide-angle lens, 10 elements, 1.308 mm, f/1.97708. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.065  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (-1.13272, 0.00128145, -4.94678e-05, 6.60284e-07, -2.97937e-09, 0.0),
    4: (-0.82362, 0.00381367, 0.000182307, 1.31899e-08, -1.24802e-06, 0.0),
    5: (-10.0, -0.00503432, -5.61504e-06, 8.77802e-06, 1.89102e-07, -2.18462e-08),
    6: (-1.07822, -0.0082511, 0.000282644, 0.000112986, -6.32666e-06, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (21.8119, 1.4, 1.91082),  # 1
    (9.9492, 2.016, None),
    (8.5911, 2.0666, 1.5441),
    (2.4445, 4.4261, None),
    (5.702, 1.3, 1.5441),  # 5
    (1.8005, 1.6351, None),
    (14.3555, 1.1967, 1.94595),
    (-9.6706, 1.553, None),
    (0.0, 0.459, None),
    (21.1574, 1.5, 1.94595),  # 10
    (4.0009, 0.01, 1.56732),
    (4.0009, 1.3318, 1.713),
    (-5.5816, 0.3526, None),
    (9.9063, 0.8, 1.94595),
    (5.6086, 0.2982, None),  # 15
    (6.4876, 1.544, 1.59282),
    (-12.9374, 0.3099, None),
    (5.9789, 1.5042, 1.59282),
    (127.9672, 1.947, None),
    (0.0, 0.8, 1.5168),  # 20
    (0.0, 0.010013, None),  # 21
]


def build(table, distance=1e10):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
    for i, (radius, thickness, index) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, index] if index else [radius, thickness])
        if i == min(STOP, len(table)):
            sm.set_stop()
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, *terms],  # starts with r^2
            )
    opm.update_model()
    return opm


def focal_length(opm):
    """1 / power, also if the last medium is not air."""
    return float(opm["analysis_results"]["parax_data"].fod.fl_obj)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
