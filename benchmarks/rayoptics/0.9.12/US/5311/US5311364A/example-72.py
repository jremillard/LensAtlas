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
    6: (0.002945, -7.9687e-06, 1.93752e-08, -1.81827e-09, 5.095e-11),
    7: (-0.007394, 3.0204e-06, -1.87387e-08, 7.64002e-10, 2.8663e-12),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (19.67, 6.848, 1.816),  # 1
    (138.378, 2.054, 1.83195),
    (37.237, 0.1, None),
    (13.726, 2.643, 1.847),
    (10.061, 10.093, None),  # 5
    (-10.03, 2.183, 1.847),
    (-13.597, 0.1, None),
    (-92.487, 2.408, 1.81605),
    (118.396, 5.68, 1.8224),
    (-20.381, 29.167, None),  # 10
    (0.0, 0.7, 1.51633),
    (0.0, 0.006876525, None),  # 12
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
