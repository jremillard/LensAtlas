"""Camera lens, 7 elements, 18.3 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.92  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (2.31354, 4.3906e-05, -1.54647e-06, 9.94796e-08, -1.38635e-09),
    13: (-2.16285, 0.000275665, 4.58115e-06, 1.02845e-07, -1.35694e-09),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (50.0, 0.8, 1.51633),  # 1
    (11.239, 2.03, None),
    (-17.41, 0.6, 1.6727),
    (0.0, 0.2, None),
    (12.482, 2.3, 1.7725),  # 5
    (-33.848, 1.51, None),
    (0.0, 1.0, None),
    (13.642, 2.82, 1.883),
    (-8.732, 0.6, 1.69895),
    (16.067, 1.85, None),  # 10
    (-8.748, 0.8, 1.64769),
    (-37.243, 1.2, 1.8208),
    (-13.097, 12.72, None),
    (0.0, 1.4, 1.5168),
    (0.0, 0.500144, None),  # 15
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
