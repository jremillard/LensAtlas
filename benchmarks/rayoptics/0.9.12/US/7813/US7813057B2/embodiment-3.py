"""Miniature camera lens, 4 elements, 3.31 mm, f/2.45. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.16  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-3.3745, 0.189816, -0.137891, 0.171544, -0.180074, -0.0660094, 0.0),
    2: (-67.5926, -0.0135367, -0.0783622, -0.213284, 0.147256, 0.0, 0.0),
    4: (2.71824, -0.137477, 0.523756, -0.755989, 1.8242, 0.0, 0.0),
    5: (4.52769, -0.205949, 0.444448, -0.258272, 0.431755, 0.0, 0.0),
    6: (-4.13081, -0.173171, 0.0734159, -0.0377955, 0.00624241, 0.0, 0.0),
    7: (-12.9561, -0.00379245, -0.0469829, 0.0229643, -0.0100581, 0.00245555, -0.000313819),
    8: (-1.82404, -0.59359, 0.575712, -0.356794, 0.120361, -0.0198263, 0.00125188),
    9: (-3.6196, -0.319459, 0.239775, -0.119836, 0.0305028, -0.00373899, 0.000190911),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.29077, 0.562, 1.544),  # 1
    (5.9809, 0.048, None),
    (0.0, 0.507, None),
    (-1.43522, 0.344, 1.632),
    (-2.16389, 0.309, None),  # 5
    (1.76201, 0.372, 1.544),
    (1.54444, 0.271, None),
    (1.25321, 0.482, 1.53),
    (1.17334, 0.2, None),
    (0.0, 0.3, 1.517),  # 10
    (0.0, 0.474, None),  # 11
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
