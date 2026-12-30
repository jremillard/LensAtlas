"""Miniature camera lens, 3 elements, 5.413 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.27  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-0.76417, 0.0042634, 0.00070946, 8.3522e-05, 2.2563e-05),
    2: (12.08, 0.0076363, -0.00096051, 0.0012099, -0.0003228),
    4: (0.4778, 0.004658, -0.04859, 0.029449, -0.003594),
    5: (-0.45129, -0.03136, 0.0095481, -0.0021117, 0.00074248),
    6: (-0.964124, -0.060741, 0.013571, -0.00098325, -4.9719e-05),
    7: (-6.4011, -0.017861, 0.0001654, 0.00011796, -1.0468e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (3.262, 1.267, 1.53048),  # 1
    (20.506, 0.605, None),
    (0.0, 1.011, None),
    (-2.627, 1.329, 1.53048),
    (-1.75, 0.1, None),  # 5
    (6.747, 1.769, 1.5834),
    (2.711, 0.5, None),
    (0.0, 0.5, 1.5168),
    (0.0, 0.9262256, None),  # 9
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
