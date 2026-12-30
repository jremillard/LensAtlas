"""Camera lens, 6 elements, 5.501 mm, f/3.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.28  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0661293, -0.00240423, 0.000552617, 3.87562e-06, -0.000165113),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (6.34, 0.6, 1.51633),  # 1
    (2.376, 3.5, None),
    (4.977, 1.65, 1.60311),
    (-5.554, 1.17, None),
    (0.0, 1.78, None),  # 5
    (-2.451, 0.6, 1.84666),
    (17.391, 0.13, None),
    (-822.664, 2.2, 1.804),
    (-3.983, 0.2, None),
    (10.2, 2.2, 1.7725),  # 10
    (-20.119, 1.99, None),
    (0.0, 2.2, 1.51633),
    (0.0, 0.9968156, None),  # 13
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
