"""Camera lens, 8 elements, 28.2 mm, f/2.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    12: (1.6126, -0.00017912, -5.1823e-07, -3.9278e-08, 5.1059e-10),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-14.593, 1.0, 1.63665),  # 1
    (215.917, 0.05, None),
    (15.427, 3.14, 1.834),
    (-12.377, 0.8, 1.83812),
    (-29.227, 1.0, None),  # 5
    (0.0, 2.84, None),
    (-9.704, 0.9, 1.55978),
    (-19.329, 0.05, None),
    (30.9, 4.45, 1.834),
    (-7.417, 0.8, 1.72008),  # 10
    (-66.298, 2.33, None),
    (-12.454, 0.1, 1.5194),
    (-10.71, 0.9, 1.5168),
    (-66.219, 17.158935, None),  # 14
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
