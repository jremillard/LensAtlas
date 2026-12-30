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
    8: (10.542519, -2.08168e-06, 5.05388e-09, 6.92412e-12, 8.64832e-13),
    10: (-0.03396, 1.98952e-06, -1.33608e-08, 8.78627e-12, 4.08485e-13),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (20.18, 6.765, 1.816),  # 1
    (133.962, 1.892, 1.83899),
    (38.742, 0.1, None),
    (13.778, 2.746, 1.847),
    (10.067, 10.419, None),  # 5
    (-10.154, 2.209, 1.847),
    (-13.859, 0.1, None),
    (-93.882, 2.191, 1.78937),
    (95.067, 5.388, 1.82274),
    (-20.316, 28.699, None),  # 10
    (0.0, 0.7, 1.51633),
    (0.0, 1.119227, None),  # 12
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
