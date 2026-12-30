"""Miniature camera lens, 3 elements, 2.63 mm, f/2.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.13  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-1.3953, 0.12366, -0.12861, -0.069311, 0.24676, -14.445, 0.0),
    3: (-1.0, -0.2718, -0.6751, -0.58245, -5.2149, -0.5355, 0.0),
    4: (0.04745, -0.38049, 0.98171, -1.2047, -11.811, 4.0529, 45.102),
    5: (3.7401, -0.22431, 1.144, -0.093353, -1.1598, 2.2264, -0.65253),
    6: (-3.0589, -0.4293, 0.27631, -0.086468, -0.0092893, 0.0099517, -0.00031275),
    7: (-2.9754, -0.33797, 0.20726, -0.089116, 0.014944, 0.00014141, -0.00038743),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.094, None),  # 1
    (1.026, 0.41, 1.544),
    (22.222, 0.261, None),
    (-1.059, 0.476, 1.634),
    (-2.005, 0.471, None),  # 5
    (0.883, 0.384, 1.53),
    (0.84, 0.5, None),
    (0.0, 0.2, 1.517),
    (0.0, 0.453, None),  # 9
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
