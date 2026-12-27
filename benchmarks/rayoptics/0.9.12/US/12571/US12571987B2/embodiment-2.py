"""US12571987B2/embodiment-2: camera lens, 4 elements, 18.003 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 18.003 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (5.428, 1.2, (1.537, 55.7)),  # 1: stop
    (-23.359, 0.3, None),
    (-13.891, 0.8, (1.57, 37.4)),
    (-14.166, 0.3, None),
    (-15.3029, 0.8, (1.57, 37.4)),  # 5
    (-41.1437, 0.177, None),
    (-32.728, 0.545, (1.619, 25.9)),
    (15.6308, 1.0, None),
    (0.0, 2.5, (1.518, 64.2)),
    (0.0, 11.5, (1.518, 64.2)),  # 10
    (0.0, 3.0, (1.518, 64.2)),
    (0.0, 0.3, None),
    (0.0, 0.21, (1.518, 64.2)),
    (0.0, 0.3, None),
]

ASPHERES = {  # surface: K, A4, A6
    1: (-0.427289636, 1.35352e-04, -3.6135e-05),
    2: (-10.96366395, 7.23892e-05, 8.20897e-05),
    3: (-6.51352873, 5.29063e-04, 1.6957e-04),
    4: (-37.04127429, -8.64e-06, 3.03313e-04),
    5: (-10.76862408, 3.678668e-03, 3.38754e-04),
    6: (-98.79646204, 1.369146e-03, 5.35777e-04),
    7: (-94.95677185, 1.178011e-03, 2.20387e-04),
    8: (-12.94419926, 4.860345e-03, -1.42782e-05),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 7}  # number: front surface


def build(table, epd, first=1):
    """Surfaces of the lens from number `first` on."""
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = 1e10
    for number, (radius, thickness, glass) in enumerate(table, start=first):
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


lens = build(ROWS, EPD)
out = {"f": first_order(lens).efl}
out["bf"] = first_order(lens).bfl
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = first_order(build(pair, 0.1, first=front)).efl
print(json.dumps(out))
