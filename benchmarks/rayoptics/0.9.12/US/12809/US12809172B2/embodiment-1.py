"""Small projection lens for display glasses, 9 mm, embodiment 1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.45  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-5.754, 0.0018, -0.00075, 0.000397, -0.000213, 7.68e-05, -1.8e-05, 2.63e-06, -2.15e-07, 7.5e-09),
    2: (-0.207, 0.0202, -0.00861, 0.00362, -0.00122, 0.000291, -4.45e-05, 3.88e-06, -1.4e-07, -7.88e-10),
    4: (-2.557, -0.0226, 0.0163, -0.00842, 0.00319, -0.00088, 0.000168, -2.06e-05, 1.41e-06, -3.92e-08),
    5: (-4.721, -0.00374, 0.0107, -0.00706, 0.00304, -0.00095, 0.000209, -2.97e-05, 2.41e-06, -8.33e-08),
    6: (-48.141, 0.00921, -0.00239, 0.000942, -0.00023, 3.5e-05, -4.76e-06, 8.57e-07, -1.08e-07, 5.29e-09),
    7: (-0.144, -0.00112, 0.000708, -0.000327, 0.000126, -3e-05, 2e-06, 4.49e-07, -8.47e-08, 4.04e-09),
    8: (-3.114, -0.00625, 0.00548, -0.00145, 0.000101, 3.34e-05, -1.57e-05, 3.24e-06, -3.28e-07, 1.28e-08),
    9: (-4.062, -0.00587, 0.00644, -0.00249, 0.000803, -0.00022, 3.94e-05, -4.31e-06, 2.55e-07, -6.27e-09),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (6.135, 1.154, 1.883),  # 1
    (-7.95, -0.144, None),
    (0.0, 0.537, None),
    (12.5, 0.3, 1.7),
    (1.952, 0.7894, None),  # 5
    (7.78, 1.5, 1.732),
    (-7.726, 1.391, None),
    (-2.272, 0.378, 1.899),
    (-2.719, 1.58, None),
    (-3.276, 0.351, 1.478),  # 10
    (-17.023, 0.05, None),
    (34.86, 2.309, 1.885),
    (-8.21, 0.404, None),
    (0.0, 0.11, 1.517),
    (0.0, 0.722, None),  # 15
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
out["image"] = focus(lens)
print(json.dumps(out))
