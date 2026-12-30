"""Camera lens, 5 elements, 1.306 mm, f/2.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.065  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    9: (-2.2388, 0.00424507, 0.00148443, -0.000129917, 1.19586e-05),
    10: (-3.791, 0.00257583, 0.0042815, -0.00108079, 0.000225792),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (12.56, 1.0, 1.883),  # 1
    (2.2, 2.77, None),
    (-4.464, 4.0, 1.92286),
    (-5.057, 2.74, None),
    (0.0, 0.82, None),  # 5
    (7.864, 3.15, 1.58313),
    (-2.86, 1.0, 1.92286),
    (-8.963, 0.2, None),
    (4.239, 2.6, 1.52542),
    (-5.934, 0.2, None),  # 10
    (0.0, 2.5, 1.54771),
    (0.0, 0.5, None),
    (0.0, 0.5, 1.51633),
    (0.0, 0.5, None),  # 14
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
