"""Miniature camera lens, 3 elements, 3.7 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.18  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-16.1821, 0.126339, -0.149453, 0.121928, -0.0759444),
    3: (-6.29733, -0.170865, 0.0669123, -0.0354099, 0.00645041),
    4: (-3.46803, -0.175461, 0.175124, -0.103858, 0.0337914),
    5: (87.1851, -0.0994954, 0.11173, -0.0514524, 0.0129992),
    6: (-5.81742, 0.00406992, -0.00985788, -0.00220726, 0.000706212),
    7: (-12.8505, 0.0520884, -0.0400771, 0.0089736, -0.000809832),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.33, None),  # 1
    (2.415, 1.5, 1.58913),
    (-1.231, 0.18, None),
    (-0.739, 0.8, 1.81474),
    (-13.424, 0.15, None),  # 5
    (1.251, 1.1, 1.6935),
    (6.116, 1.88, None),  # 7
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
