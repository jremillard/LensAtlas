"""Scanner reading lens, 6 elements, 43 mm, f/3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (-0.016895, 7.2244e-06, -4.25001e-08, 1.83357e-10, -9.1072e-13),
    8: (3.453284, -6.1615e-07, -1.02581e-08, -9.20626e-11, 8.4901e-13),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (19.721, 7.033, 1.816),  # 1
    (123.644, 2.248, 1.84666),
    (37.921, 0.1, None),
    (13.27, 2.528, 1.84666),
    (9.777, 10.14, None),  # 5
    (-9.972, 2.277, 1.84666),
    (-13.597, 0.163, None),
    (-99.449, 2.432, 1.84666),
    (212.254, 5.753, 1.816),
    (-20.142, 28.832, None),  # 10
    (0.0, 0.7, 1.51633),
    (0.0, 0.006094919, None),  # 12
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
