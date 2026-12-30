"""Camera lens, 4 elements, 100 mm, f/3.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A5, A6, A7, A8, A9, A10
    3: (-0.018871500000000003, -7.59623e-07, 7.00775e-08, -2.91667e-09, -7.563669999999999e-11, 2.63583e-13, 1.0005999999999999e-13, 4.13704e-15),
    8: (-0.188774, -3.1318599999999998e-06, 7.53868e-07, -7.92214e-08, 7.05623e-10, 1.23128e-10, 1.95651e-12, -3.15609e-13),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (29.056, 10.59, 1.6968),  # 1
    (64.537, 3.53, None),
    (-87.13, 2.35, 1.567),
    (32.677, 3.55, None),
    (43.107, 5.0, 1.492),  # 5
    (-50.395, 21.44, None),
    (-16.768, 5.82, 1.567),
    (-20.594, 52.405712, None),  # 8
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, 0.0, *terms],  # starts with r^1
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
out["f_element1"] = focal_length(build([(radius, thickness, index), (ROWS[1][0], 0.0, None)], first=1))
radius, thickness, index = ROWS[6]
out["f_element4"] = focal_length(build([(radius, thickness, index), (ROWS[7][0], 0.0, None)], first=7))
print(json.dumps(out))
