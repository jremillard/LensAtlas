"""Miniature camera lens, 5 elements, 5.48 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.27  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-9.413, 0.41168, -0.73665, 1.7487, -3.5538, 5.5163, -5.968, 4.1859, -1.6995, 0.30346),
    2: (5.7434, -0.010317, 0.072165, -0.34916, 1.2846, -3.051, 4.6162, -4.2951, 2.2432, -0.5033),
    3: (-2.5186, 0.013172, 0.072797, 0.2094, -1.3656, 3.5371, -5.2542, 4.5733, -2.1455, 0.40801),
    4: (-73.3485, 0.0507, 0.20417, -0.54719, 1.8994, -4.4621, 6.8427, -6.1422, 2.8439, -0.4481),
    5: (99.0, -0.14561, 0.11719, -0.25713, 1.2581, -3.3013, 5.5925, -5.8305, 3.3563, -0.81976),
    6: (-99.0, -0.10628, 0.17413, -0.48834, 1.5359, -2.892, 3.56, -2.756, 1.2084, -0.23179),
    7: (-4.2644, -0.14188, 0.025341, -0.046865, 0.066386, -0.050989, 0.024959, -0.0075636, 0.0012831, -9.3491e-05),
    8: (-3.8891, -0.079348, 0.011092, -0.010635, 0.0163, -0.012087, 0.0049106, -0.0011299, 0.00013884, -7.1158e-06),
    9: (2.2799, -0.063294, 0.041487, -0.01866, 0.0054822, -0.001226, 0.00022756, -3.1242e-05, 2.5706e-06, -9.1493e-08),
    10: (-71.0811, -0.042359, 0.0052242, 0.0016123, -0.00076425, 0.00015964, -2.9569e-05, 4.7795e-06, -4.4546e-07, 1.6349e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.426, 0.6486, 1.55),  # 1
    (14.962, 0.2431, None),
    (-4.8389, 0.23, 1.64),
    (6.2099, 0.3868, None),
    (65.8742, 0.2466, 1.67),  # 5
    (-16.7642, 1.1064, None),
    (2.8838, 0.3174, 1.55),
    (1.7797, 0.4498, None),
    (7.5085, 0.6551, 1.64),
    (5.5986, 0.1362, None),  # 10
    (0.0, 0.3, 1.52),
    (0.0, 0.59, None),  # 12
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
