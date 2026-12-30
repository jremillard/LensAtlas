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
    4: (-0.045443, -3.56915e-06, -1.26981e-08, 1.63937e-10, -3.04759e-12),
    6: (0.002306, -8.61933e-06, 5.71006e-08, -2.89816e-09, 3.14123e-11),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (19.476, 6.657, 1.816),  # 1
    (136.781, 1.981, 1.79302),
    (39.624, 0.1, None),
    (15.943, 2.876, 1.847),
    (10.819, 9.753, None),  # 5
    (-10.645, 2.292, 1.847),
    (-14.515, 0.1, None),
    (-86.3, 1.526, 1.79578),
    (85.752, 4.882, 1.835),
    (-20.658, 28.786, None),  # 10
    (0.0, 0.7, 1.51633),
    (0.0, 1.096416, None),  # 12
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
