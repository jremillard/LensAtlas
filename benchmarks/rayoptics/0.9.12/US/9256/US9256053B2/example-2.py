"""Miniature camera lens, 5 elements, 4.198 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.21  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-4.8420898, 0.32951474, -0.20525052, 0.16948452, -0.011209684, -0.0023256893, -0.014351598),
    2: (-11.000009, 0.11796924, -0.11119895, 0.20745686, -0.24795691, 0.061670633, 0.073514425),
    3: (9.0, 0.10214963, -0.027410216, 0.23910481, -0.77901878, 1.0999936, -0.46463219),
    4: (7.2590464, 0.030281595, 0.082658998, -0.014429864, 0.11122259, 0.4184363, 0.027086248),
    6: (-10.9999902, -0.085873701, -0.30785316, 0.87609895, -1.0180307, 0.44889302, 0.0),
    7: (6.7719996, 0.044334651, -0.062910042, 0.13616741, -0.040879099, 0.012327916, 0.0),
    8: (-3.2808747, 0.038163556, -0.029664484, -0.1701204, 0.2011016, -0.1026624, 0.016674197),
    9: (-3.8448612, 0.022246212, 0.011300139, -0.067691164, 0.041372374, -0.010792564, 0.00028071879),
    10: (-11.000007, -0.025082778, -0.018460873, 0.023141628, -0.0094514868, 0.0016289584, -0.00010067405),
    11: (-11.000006, -0.083461626, 0.040890004, -0.016194409, 0.0042212011, -0.00065801516, 4.1586946e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.21985, 0.65, 1.5434),  # 1
    (-19.3296, 0.019, None),
    (-50.14063, 0.203, 1.63551),
    (2.85352, 0.059, None),
    (0.0, 0.347, None),  # 5
    (-2.75218, 0.526, 1.63551),
    (-3.15253, 0.552, None),
    (-1.56264, 0.338, 1.5434),
    (-1.20206, 0.625, None),
    (-12.72238, 0.2, 1.5434),  # 10
    (2.01524, 0.5, None),
    (0.0, 0.3, 1.5168),
    (0.0, 0.087, None),  # 13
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
