"""Camera lens, 14 elements, 1 mm, f/1.37. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A4, A6
    19: (-1.0, -0.19841448, -0.021897588),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.6, 0.162, 1.62),  # 1
    (4.22, 0.03, None),
    (4.22, 0.078, 1.63),
    (1.305, 0.499, None),
    (6.2, 0.09, 1.62),  # 5
    (1.63, 0.294, None),
    (-36.01, 0.232, 1.67),
    (-2.79, 0.003, None),
    (3.76, 0.0908, 1.713),
    (1.18, 0.534, None),  # 10
    (-1.11, 0.186, 1.74),
    (-1.49, 0.01, None),
    (4.22, 0.411, 1.73),
    (-2.03, 0.013, None),
    (1.437, 0.667, 1.744),  # 15
    (4.917, 0.052, None),
    (12.55, 0.105, 1.756),
    (1.342, 0.32, None),
    (0.0, 0.157, 1.548),
    (-3.119, 0.079, None),  # 20
    (-2.837, 0.075, 1.805),
    (1.691, 0.32, 1.51),
    (-2.068, 0.004, None),
    (-21.43, 0.172, 1.713),
    (-2.47, 0.004, None),  # 25
    (-29.95, 0.175, 1.713),
    (-1.932329, 1.37816, None),  # 27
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
out["bf"] = focus(lens)
print(json.dumps(out))
