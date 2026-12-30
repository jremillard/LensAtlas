"""Camera lens, 5 elements, 9.1 mm, f/4.11. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 5
EPD = 0.46  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 0.0001815, 3.351e-06, -5.326e-08, 1.53e-09),
    3: (0.0, -0.000564, -5.567e-05, 2.694e-06, 6.969e-10),
    9: (0.0, -0.001688, 1.495e-05, -2.485e-06, -7.742e-09),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (11.94, 2.76, 1.5114),  # 1
    (4.3, 6.56, None),
    (3.911, 2.54, 1.5114),
    (3.903, 0.86, None),
    (0.0, 1.87, None),  # 5
    (7.059, 3.42, 1.77621),
    (-6.395, 0.65, 1.81263),
    (36.339, 1.0, None),
    (7.925, 1.5, 1.5114),
    (18.83, 7.86, None),  # 10
]


def build(table, distance=1e10, first=1):
    """first: number of the first row in the lens."""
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
        if first + i - 1 in ASPHERES:
            conic, *terms = ASPHERES[first + i - 1]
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
radius, thickness, index = ROWS[6]
out["f_element4"] = focal_length(build([(radius, thickness, index), (ROWS[7][0], 0.0, None)], first=7))
print(json.dumps(out))
