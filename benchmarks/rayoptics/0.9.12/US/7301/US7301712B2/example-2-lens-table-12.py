"""Telephoto lens, 3 elements, 3.3 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.17  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-2.6276, -0.18738, 0.19184, -0.89468, 0.7504),
    3: (-3.0386, -0.17124, -0.0014963, 0.024987, -0.042838),
    4: (0.0, 0.0059413, 0.015563, -0.0033203, 0.00016576),
    5: (-4.8199, 0.01538, 0.021836, -0.012885, 0.0031166),
    6: (0.0, -0.046658, 0.021561, -0.0043006, 0.00017143),
    7: (-57.2784, -0.032297, 0.014832, -0.0015028, -0.00016629),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.15, None),  # 1
    (-4.4414, 1.0851, 1.52542),
    (-0.7656, 0.1025, None),
    (7.3594, 0.6, 1.58423),
    (0.8221, 0.8483, None),  # 5
    (3.51, 1.1893, 1.52542),
    (-5.2488, 0.5, None),
    (0.0, 1.0, 1.51633),
    (0.0, 0.1653, None),  # 9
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
