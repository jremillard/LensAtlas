"""Near-infrared lens, 4 elements, 3.614 mm, f/2.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.18  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.009547, -0.0309, -0.123, 0.12, -0.135),
    4: (-0.38324, 0.0, 0.0, 0.0, 0.0),
    5: (-0.17923, 0.0, 0.0, 0.0, 0.0),
    6: (3.536838, 0.0, 0.0, 0.0, 0.0),
    7: (0.0, 0.722, 0.0, 0.0, 0.0),
    8: (0.0, -1.04, 0.0, 0.0, 0.0),
    9: (0.0, 0.408, -1.76, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.3176, None),  # 1
    (1.052815, 0.52, 1.6175),
    (-50.0992, 0.04, None),
    (0.89579, 0.32, 1.6175),
    (0.513552, 0.801427, None),  # 5
    (-1.19688, 0.28, 1.6175),
    (0.445971, 0.184473, None),
    (1.020037, 0.4, 1.6175),
    (-0.62529, 0.1, None),  # 9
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
