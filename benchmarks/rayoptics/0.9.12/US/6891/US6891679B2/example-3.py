"""Miniature camera lens with a fluid lens for focusing, 4.036 mm, f/2.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 0.2  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.697017, -0.000103035, 0.000163059, -3.7285e-05, 2.83449e-06, 0.0),
    6: (0.91572, -0.003857, 0.0011925, 0.0015434, -0.0010585, 0.0),
    7: (19.004, 0.0014293, 0.066467, -0.10545, -0.02101, 0.0),
    9: (-0.19422, -0.02567, -0.2352, 0.34025, -0.071481, 0.0),
    10: (-2.8233, -0.21793, 0.13119, -0.085911, 0.026341, 0.0006505),
    11: (-97.657, -0.062544, 0.030029, -0.0045729, -0.0002419, 5.366e-05),
    12: (-10.932, -0.069262, 0.016497, -0.0018007, -1.619e-05, 1.1347e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (10.403, 0.5, 1.51633),  # 1
    (0.0, 0.4, 1.5151),
    (7.173, 0.4, 1.333),
    (0.0, 0.4, 1.51633),
    (16.31, 0.3, None),  # 5
    (1.818, 1.0, 1.5318),
    (3.713, 0.25, None),
    (0.0, 0.62, None),
    (-1.687, 1.22, 1.5318),
    (-0.9, 0.1, None),  # 10
    (6.8, 0.78, 1.583),
    (1.534, 1.728, None),  # 12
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
