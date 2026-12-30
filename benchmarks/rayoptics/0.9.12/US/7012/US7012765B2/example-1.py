"""Camera lens, 4 elements, 4.65 mm, f/4.12. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.23  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (83.9056, -0.0795109, 0.0090704, -0.136266, 0.0, 0.0),
    2: (0.262549, 0.0, 0.0, 0.0, 0.0, 0.0),
    3: (-0.696564, 0.0536294, 0.0215506, -0.00190238, 0.0, 0.0),
    4: (-52.5529, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (-44.3794, 0.0, 0.0, 0.0, 0.0, 0.0),
    6: (-4.37267, -0.0458027, 0.0219871, -0.00390408, 0.000367144, -1.40145e-05),
    7: (-2.71095, -0.050228, 0.0103605, -0.00155149, 5.49648e-05, -7.61123e-06),
    8: (-5.60134, -0.0364013, 0.00519954, -0.000512102, -3.55924e-05, 4.52479e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (7.236, 1.28, 1.53175),  # 1
    (-1.651, 0.58, None),
    (-1.094, 0.65, 1.583),
    (-7.018, 0.17, None),
    (-3.852, 1.07, 1.53175),  # 5
    (-1.674, 0.15, None),
    (1.981, 0.74, 1.53175),
    (1.681, 1.29, None),
    (0.0, 0.47, 1.5488),
    (0.0, 0.2, None),  # 10
    (0.0, 0.3, 1.51633),
    (0.0, 0.4924461, None),  # 12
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
