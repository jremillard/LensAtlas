"""Camera lens, 2 elements, 3.824 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 0.19  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 0.02677496, -0.003582283, 0.0004450087, -2.359879e-05),
    2: (4.195393, 0.05203218, -0.0006019565, 0.002687157, 0.00141409),
    4: (0.0885773, 0.007913814, 0.003195183, 0.0002726768, -2.037007e-06),
    5: (-0.940646, 0.008471107, 0.001139263, -0.001919901, 0.002143458),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-20.0, 1.5, 1.49194),  # 1
    (3.368, 0.8, None),
    (0.0, 1.5, None),
    (4.782, 2.2, 1.49194),
    (-2.495, 0.0, None),  # 5
    (0.0, 1.0, None),
    (0.0, 1.95, 1.51633),
    (0.0, 3.3574, None),  # 8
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
out["bf"] = focus(lens)
radius, thickness, index = ROWS[0]
out["element_1"] = focal_length(build([(radius, thickness, index), (ROWS[1][0], 0.0, None)], first=1))
radius, thickness, index = ROWS[3]
out["element_2"] = focal_length(build([(radius, thickness, index), (ROWS[4][0], 0.0, None)], first=4))
print(json.dumps(out))
