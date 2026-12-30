"""Miniature camera lens, 3 elements, 4.95 mm, f/2.85. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.25  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-0.970328, 0.0151053, 0.00273046, 9.9866e-06, -4.76089e-05),
    2: (2.682678, -0.00701473, -0.00121862, -0.00155074, 0.000944552),
    4: (-1.50085, -0.000697111, -0.184489, 0.185819, -0.0996023),
    5: (-4.182068, -0.0966697, 0.0140262, 0.0091299, -0.002391),
    6: (-25.85705, -0.0256731, 0.00547766, -0.000440708, 4.74186e-06),
    7: (-2.26e+27, -0.014238, -0.0021053, 0.000523609, -3.25722e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.98177, 1.077541, 1.58313),  # 1
    (5.29359, 0.40946, None),
    (0.0, 0.837823, None),
    (-1.11735, 0.59787, 1.82114),
    (-1.88183, 0.1, None),  # 5
    (3.59525, 1.395897, 1.76802),
    (-182.862, 1.978676, None),
    (0.0, 0.3, 1.56883),
    (0.0, 0.01897897, None),  # 9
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
