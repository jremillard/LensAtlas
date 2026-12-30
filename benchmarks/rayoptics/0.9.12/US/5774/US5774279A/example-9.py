"""Camera lens, 4 elements, 2.7 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.13  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-0.544931, -0.00069703, 0.00104128, -0.00017726, 1.86613e-05, -5.77527e-07),
    8: (-2.34721, -0.00586974, -0.000486581, -0.000107838, 4.34738e-05, -3.89722e-06),
    10: (-8.06334, -0.000121451, -0.00264847, 0.0012672, -0.000313096, 3.11631e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (27.429, 1.0, 1.492),  # 1
    (2.757, 6.27, None),
    (0.0, 2.0, 1.514),
    (0.0, 1.0, 1.492),
    (0.0, 4.6, None),  # 5
    (3.466, 1.5, 1.48749),
    (-10.124, 0.6, None),
    (11.65, 2.4, 1.492),
    (-2.071, 0.9, 1.583),
    (14.5, 1.0, None),  # 10
    (0.0, 0.8, 1.51633),
    (0.0, 2.381053, None),  # 12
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
