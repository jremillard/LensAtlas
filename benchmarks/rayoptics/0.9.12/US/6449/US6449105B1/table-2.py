"""Camera lens, 2 elements, 2.879 mm, f/2.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 4
EPD = 0.14  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (1.914, 0.05612, -0.004885, -0.0008339, 0.00414),
    2: (1.053, 0.148, 0.03708, -0.1625, 0.4518),
    5: (1082.0, -0.01334, -0.011, -0.03116, 0.04231),
    6: (-0.5559, -0.00734, 0.0164, -0.02368, 0.005129),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.6, 0.8, 1.491),  # 1
    (1.09, 0.72, None),
    (0.0, 0.2, None),
    (0.0, 0.44, None),
    (-34.7, 0.99, 1.491),  # 5
    (-1.14, 0.16, None),
    (0.0, 2.0, None),
    (0.0, 1.2, 1.52),
    (0.0, 0.9288735, None),  # 9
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
radius, thickness, index = ROWS[0]
out["element_1"] = focal_length(build([(radius, thickness, index), (ROWS[1][0], 0.0, None)], first=1))
radius, thickness, index = ROWS[4]
out["element_2"] = focal_length(build([(radius, thickness, index), (ROWS[5][0], 0.0, None)], first=5))
print(json.dumps(out))
