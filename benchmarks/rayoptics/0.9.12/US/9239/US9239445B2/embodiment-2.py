"""Miniature camera lens, 3 elements, 1.007 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, 1.7561355, -4.7483345, 28.70249, -87.058066, 156.3113, 0.0),
    2: (-2.691988, 4.9768916, 12.253923, -565.16492, 11422.626, -55088.931, 0.0),
    4: (79.55649, 0.49135067, -29.609457, 270.28075, 386.65537, -16810.02, 93089.076),
    5: (-0.8902057, 5.27478, -47.780443, 219.54188, -223.85741, -2232.5315, 7820.2745),
    6: (-235.3527, -1.0821187, -12.599217, 60.170011, -99.428194, 87.242637, 118.88525),
    7: (-7.103345, -1.6647726, 3.3803867, -5.9186668, 14.089898, -29.840437, 38.83636),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.762649, 0.3081297, 1.5441),  # 1
    (1.230835, 0.1580928, None),
    (0.0, 0.1637645, None),
    (3.906848, 0.6088281, 1.5441),
    (-0.2984624, 0.02, None),  # 5
    (2.704055, 0.2220229, 1.635505),
    (0.4256271, 0.1321043, None),
    (0.0, 0.21, 1.5168),
    (0.0, 0.4787061, None),  # 9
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
# From surface 7, the last one with power.
out["bf"] = focus(lens) + sum(thickness for _, thickness, _ in ROWS[6:-1])
print(json.dumps(out))
