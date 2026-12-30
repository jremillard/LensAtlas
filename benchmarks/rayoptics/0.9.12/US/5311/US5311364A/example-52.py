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
    3: (0.760176, 2.28114e-06, -1.11753e-08, -3.876e-11, 7.21837e-13),
    10: (-0.050494, 2.15463e-06, -6.94992e-09, 4.70402e-11, -7.40005e-14),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (19.62, 7.059, 1.816),  # 1
    (108.907, 2.632, 1.84666),
    (40.802, 0.1, None),
    (16.176, 2.899, 1.84666),
    (10.994, 10.402, None),  # 5
    (-9.265, 2.36, 1.84666),
    (-12.442, 0.1, None),
    (-141.098, 2.41, 1.84666),
    (108.753, 5.388, 1.816),
    (-21.031, 27.023, None),  # 10
    (0.0, 0.7, 1.51633),
    (0.0, 1.120181, None),  # 12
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
