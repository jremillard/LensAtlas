"""Miniature camera lens, 4 elements, 2.68 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.14  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (0.0, -0.011334, -0.19665, 1.7689, -10.368, 27.344, -0.66545, -179.17, 400.38, -284.84),
    3: (0.0, -0.18269, -1.0389, 12.587, -102.93, 496.1, -1462.4, 2606.2, -2580.0, 1090.1),
    4: (-45.942, -0.41786, 0.26049, -4.6591, 34.354, -152.75, 427.83, -697.85, 600.47, -207.54),
    5: (-99.0, -0.030945, -0.39126, 3.0912, -15.319, 53.514, -122.53, 176.57, -145.67, 52.399),
    6: (2.9022, 0.13234, -0.21581, -0.71281, 6.8809, -24.342, 51.371, -69.75, 56.711, -21.395),
    7: (-0.9023, 0.63175, -1.817, 5.123, -10.852, 16.148, -15.885, 9.9606, -3.6619, 0.60404),
    8: (-21.9879, -0.35783, 0.43261, -0.43354, 0.37636, -0.22898, 0.089309, -0.021302, 0.0028379, -0.0001621),
    9: (-4.9413, -0.21223, 0.22278, -0.193, 0.12142, -0.053353, 0.015794, -0.0029766, 0.00032043, -1.4938e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.1454, None),  # 1
    (1.4679, 0.7464, 1.55),
    (-500.0, 0.1915, None),
    (-4.1753, 0.2309, 1.67),
    (-75.5084, 0.2311, None),  # 5
    (-2.4084, 0.7565, 1.55),
    (-0.7069, 0.03, None),
    (3.2354, 0.474, 1.55),
    (0.6694, 0.4195, None),
    (0.0, 0.21, 1.52),  # 10
    (0.0, 0.4901, None),  # 11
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
