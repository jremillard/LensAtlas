"""Camera lens, 6 elements, 4.502 mm, f/3.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.22  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (-7.9573, -0.00446688, 0.00044011, -6.16769e-05, 1.4226e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (27.269, 0.6, 1.51633),  # 1
    (2.647, 3.89, None),
    (5.079, 1.7, 1.6097),
    (-5.083, 1.37, None),
    (0.0, 1.64, None),  # 5
    (-3.259, 0.6, 1.84666),
    (8.29, 0.16, None),
    (54.921, 2.2, 1.804),
    (-4.127, 0.2, None),
    (14.36, 2.2, 1.7725),  # 10
    (-13.003, 1.65, None),
    (0.0, 2.2, 1.51633),
    (0.0, 1.005704, None),  # 13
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
