"""Miniature camera lens, 6 elements, 3.15 mm, f/2.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.16  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-57.2351, 0.0384351, -0.359424, 0.336789, -0.518074, -0.0167515, -0.00901783),
    3: (-2.9393, -0.109407, -0.169034, 0.0179247, 0.114204, -0.197931, -0.00421505),
    4: (0.60545, -0.0343399, -0.172809, 0.392237, -0.689319, 0.927853, -0.471235),
    5: (-23.5567, -0.0290346, -0.04319, 0.154637, -0.35599, 0.385117, -0.138476),
    6: (-18.6976, -0.138124, -0.0454925, 0.249431, -0.314677, 0.133156, 0.0),
    7: (-0.368752, -0.116066, -0.0885093, 0.1103, -0.096533, 0.0299398, 0.0),
    8: (24.4726, 0.0835723, 0.0492063, -0.230157, 0.300894, -0.170101, 0.038656),
    9: (19.9921, -0.0129264, 0.00889125, 0.0129232, 0.00485775, -0.000871959, 0.0),
    10: (-20.0, -0.02736, 0.0089868, -0.0078987, -0.000790963, 0.00204908, 0.0),
    11: (-4.62452, -0.0727893, 0.14042, -0.122672, 0.0663931, -0.016966, 0.0020257),
    12: (-1.0, -0.0791567, -0.0419947, 0.0303688, -0.00662147, -0.0012805, 0.00103221),
    13: (-5.27621, -0.0970641, 0.0384345, -0.0131556, 0.00253253, -0.000238698, 4.57673e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.042, None),  # 1
    (3.7068, 0.593, 1.544),
    (-1.85342, 0.171, None),
    (-5.3581, 0.265, 1.634),
    (3.1005, 0.243, None),  # 5
    (3.147, 0.394, 1.544),
    (3.8539, 0.11, None),
    (-6.2292, 0.286, 1.544),
    (-10.117, 0.115, None),
    (11.5015, 0.725, 1.544),  # 10
    (-0.66445, 0.086, None),
    (-25.0, 0.341, 1.53),
    (0.58855, 0.7, None),
    (0.0, 0.2, 1.517),
    (0.0, 0.29, None),  # 15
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
