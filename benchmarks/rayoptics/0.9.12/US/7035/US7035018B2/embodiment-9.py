"""Miniature camera lens, 2 elements, 3.548 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 2
EPD = 0.18  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    1: (-1.021032, -0.0012793, 0.021796, 0.025773, 0.0062507, -0.027119, -0.010144, 0.029043, -0.0091086),
    2: (-3.2717, 0.079259, 0.056408, 0.0862, 0.16915, 0.2281, 0.001446, 0.051383, 0.0010557),
    3: (-0.4622, -0.0065331, 0.047434, -0.060297, -0.044922, 0.071587, 0.051626, 0.062409, -0.013387),
    4: (-1.24596, 0.012813, -0.10474, 0.029269, -0.0079075, 0.047515, -0.004123, -0.10374, 0.060866),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (3.146, 1.385, 1.51081),  # 1
    (1.724, 0.64, None),
    (-5.403, 1.5, 1.51081),
    (-1.209, 3.842271, None),  # 4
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
                coefs=[0.0, 0.0, *terms],  # starts with r^1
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
radius, thickness, index = ROWS[2]
out["f_element2"] = focal_length(build([(radius, thickness, index), (ROWS[3][0], 0.0, None)], first=3))
print(json.dumps(out))
