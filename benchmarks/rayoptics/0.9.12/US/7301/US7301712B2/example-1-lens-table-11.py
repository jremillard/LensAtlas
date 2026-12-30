"""Miniature camera lens, 3 elements, 3.73 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.19  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (20.6298, -0.14605, 0.081598, -0.41554, 0.26589),
    3: (-3.0962, -0.14289, -0.014452, 0.035563, -0.033357),
    4: (0.0, -0.0038125, 0.017604, 0.020635, -0.012278),
    5: (-4.8586, 0.0047243, 0.014633, 0.0057255, -0.0044597),
    6: (0.0, -0.050546, 0.021779, -0.0060043, 0.0003638),
    7: (-27.4772, -0.01773, 0.0051424, -0.00025695, -0.00041667),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.1696, None),  # 1
    (-11.0541, 1.1212, 1.52542),
    (-0.8354, 0.1144, None),
    (-20.1658, 0.6782, 1.58423),
    (0.8891, 0.5892, None),  # 5
    (3.2644, 1.1603, 1.52542),
    (-4.4171, 0.3, None),
    (0.0, 2.0, 1.51633),
    (0.0, 0.2469, None),  # 9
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
