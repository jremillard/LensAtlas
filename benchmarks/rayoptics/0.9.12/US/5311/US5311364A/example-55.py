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
    4: (-0.006985, -8.70244e-07, 6.70807e-09, 8.1427e-11, -2.27282e-12),
    6: (0.003408, -5.39522e-06, 1.33757e-08, -7.73716e-10, -7.6843e-12),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (19.189, 7.127, 1.816),  # 1
    (107.801, 2.314, 1.84666),
    (35.85, 0.241, None),
    (13.549, 2.336, 1.84666),
    (9.982, 10.076, None),  # 5
    (-9.059, 1.987, 1.84666),
    (-11.704, 0.303, None),
    (-85.839, 2.264, 1.84666),
    (199.991, 5.6, 1.816),
    (-20.392, 27.402, None),  # 10
    (0.0, 0.7, 1.51633),
    (0.0, 1.144355, None),  # 12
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
