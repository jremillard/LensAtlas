"""Camera lens, 4 elements, 27.188 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (0.344928349, 9.70164e-05, 2.73181e-05, -4.91204e-06, 9.3407e-07, -8.39693e-08, 2.35343e-09, -5.10444e-11, 2.31185e-11, -1.5758e-12),
    2: (0.0, -1.76601e-05, -2.14958e-06, -2.90562e-07, -8.86232e-09, 1.21392e-09, 1.51258e-10, -5.95195e-13, -1.48893e-12, -1.59842e-13),
    3: (0.0, 2.55457e-05, 6.19014e-06, 8.79374e-07, 6.91697e-08, 3.18914e-09, 1.24428e-10, 2.71575e-11, 6.20088e-12, 8.88953e-13),
    4: (-99.0, -0.001531536, 0.002042309, -0.000863204, 0.000207981, -2.99433e-05, 2.68181e-06, -1.43975e-07, 3.15609e-09, 7.55353e-11),
    5: (-11.7, -0.002948, 0.002041, -0.0006022, -1.099e-05, 4.42323e-05, -1.05033e-05, 1.13117e-06, -5.9262e-08, 1.22222e-09),
    6: (0.0, 6.24731e-05, 1.08429e-05, 1.98602e-06, 2.64153e-07, 1.79879e-08, -3.00074e-09, -1.53564e-09, -4.38528e-10, -1.07522e-10),
    7: (0.0, -0.000103984, -1.15055e-05, -1.68379e-06, -2.29467e-07, -2.61396e-08, -1.60817e-09, 1.86611e-10, -8.04452e-11, -1.71932e-11),
    8: (0.59, -0.001125, -0.001025, 0.001389, -0.0009991, 0.00039859, -9.29334e-05, 1.25407e-05, -9.0042e-07, 2.64504e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (5.818, 1.795, 1.537),  # 1
    (25.349, 0.1, None),
    (20.693, 1.159, 1.667),
    (26.185, 0.1, None),
    (9.53363, 0.811, 1.537),  # 5
    (15.1724, 0.103, None),
    (28.8904, 0.405, 1.619),
    (5.47386, 1.5, None),
    (0.0, 3.75, 1.518),
    (0.0, 17.25, 1.518),  # 10
    (0.0, 4.5, 1.518),
    (0.0, 0.3, None),
    (0.0, 0.21, 1.518),
    (0.0, 0.295, None),  # 14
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
