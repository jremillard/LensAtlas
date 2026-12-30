"""Camera lens, 6 elements, 149.16 mm, f/4.26. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    9: (0.0, 3.381e-07, 1.417e-09, 1.181e-12, -1.203e-14),
    11: (0.0, 9.225e-08, 4.169e-10, 1.621e-13, 8.726e-17),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (34.59, 10.72, 1.7725),  # 1
    (109.66, 3.09, None),
    (-158.8, 5.27, 1.72151),
    (32.75, 3.55, None),
    (260.16, 2.05, 1.58144),  # 5
    (38.41, 8.58, 1.8061),
    (-77.98, 4.21, None),
    (0.0, 5.27, None),
    (-724.96, 5.68, 1.6727),
    (-40.82, 2.56, None),  # 10
    (-35.39, 3.16, 1.883),
    (-320.91, 89.52097, None),  # 12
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
