"""Miniature camera lens, 4 elements, 4.86 mm, f/2.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.24  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-2.07392069, 0.0178713, -0.01135135, 0.00202324, -0.00227321, -0.00041114, -0.00038203),
    2: (-1732.25993, -0.06294481, -0.01786001, 0.01531758, -0.00404588, -0.00044407, 0.0),
    3: (3.1215632, -0.06908884, 0.01053542, -0.03486516, 0.05625665, -0.02629561, 0.00412059),
    4: (-0.06758017, 0.0035316, 0.00617328, -0.00910029, 0.00606197, 0.00725369, -0.00344835),
    5: (12.48362898, 0.06149396, -0.01933284, 0.01415655, -0.00579223, 0.00032084, 0.00025107),
    6: (-5.43637748, -0.02276699, 0.01935475, 0.00171344, -0.00140564, -2.822e-05, 2.629e-05),
    7: (102.12923568, -0.07425301, 0.00786627, 0.00414421, -0.00155612, 0.00019134, -6.5e-06),
    8: (-7.31317716, -0.05236823, 0.01328854, -0.003222, 0.00041276, -2.174e-05, -7e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.18594, 0.98245, 1.54414),  # 1
    (62.07713, 0.15503, None),
    (6.14648, 0.44849, 1.63193),
    (3.05749, 0.80591, None),
    (-5.51893, 0.88207, 1.54413),  # 5
    (-1.47215, 0.06407, None),
    (23.17694, 0.79186, 1.53438),
    (1.53405, 1.15637, None),
    (0.0, 0.15, 1.45844),
    (0.0, 0.3, None),  # 10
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
