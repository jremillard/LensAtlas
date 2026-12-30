"""Camera lens, 2 elements, 2.75 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.14  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-9.345, -0.31124, -0.011619, 0.060955, 0.020131),
    3: (0.0557, -0.00070484, -0.009738, -0.026776, -0.0075055),
    4: (-0.70686, 0.027421, -0.020416, 0.020119, -0.0053439),
    5: (-0.84507, 0.12355, 0.015674, 0.012923, 0.0033139),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.25, None),  # 1
    (-1.4813, 1.1, 1.50614),
    (-1.3948, 0.1, None),
    (1.2881, 1.1, 1.50614),
    (1.7046, 1.67, None),  # 5
    (0.0, 0.8, 1.5168),
    (0.0, 0.02616499, None),  # 7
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
out["f1_f2"] = None  # this program cannot calculate it
print(json.dumps(out))
