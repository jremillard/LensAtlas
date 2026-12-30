"""Miniature camera lens, 6 elements, 3.99 mm, f/1.59. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 0.2  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-0.0025, -0.0082163, 0.047778, -0.15359, 0.3127, -0.41804, 0.36276, -0.19706, 0.060683, -0.0081171),
    2: (-99.0, -0.082891, 0.38899, -0.98901, 1.747, -2.1956, 1.9076, -1.0824, 0.35878, -0.052551),
    3: (-1.1288, -0.17995, 0.5899, -1.358, 2.3768, -3.0203, 2.7006, -1.6002, 0.56347, -0.08927),
    4: (-0.2312, -0.10856, 0.1861, 0.22088, -2.1842, 6.3788, -10.219, 9.5642, -4.8971, 1.0655),
    5: (-99.0, -0.078082, 0.079847, -0.40847, 1.024, -1.6081, 1.351, -0.39842, -0.17467, 0.11195),
    6: (99.0, -0.13982, -0.030139, 0.26502, -0.64907, 0.73669, -0.49018, 0.20741, -0.051297, 0.0045966),
    7: (-99.0, -0.22309, 0.11855, -0.32774, 1.1586, -2.3043, 2.4827, -1.4824, 0.46915, -0.062488),
    8: (-99.0, -0.15787, 0.029574, -0.041876, 0.26687, -0.50897, 0.47292, -0.23936, 0.064224, -0.0071981),
    9: (-99.0, -0.01325, -0.06564, 0.006015, 0.08144, -0.10213, 0.060359, -0.020214, 0.0038287, -0.000324),
    10: (-7.1043, -0.090615, 0.10629, -0.15028, 0.13025, -0.060855, 0.016296, -0.0025448, 0.00021866, -8.1571e-06),
    11: (-2.4548, -0.11954, 0.019865, 0.010517, 0.0022858, -0.0040042, 0.0013397, -0.00021288, 1.7036e-05, -5.5513e-07),
    12: (-11.2068, -0.098764, 0.053664, -0.024681, 0.0088794, -0.0024112, 0.0004613, -5.7971e-05, 4.2578e-06, -1.3656e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.7024, 0.8413, 1.55),  # 1
    (28.1618, 0.0453, None),
    (4.2597, 0.2, 1.67),
    (2.1437, 0.3659, None),
    (28.3378, 0.496, 1.55),  # 5
    (-479.3152, 0.1341, None),
    (35.691, 0.3023, 1.67),
    (39.282, 0.2794, None),
    (-200.0, 0.654, 1.55),
    (-1.4198, 0.3296, None),  # 10
    (-3.0777, 0.3704, 1.54),
    (1.7034, 0.2077, None),
    (0.0, 0.21, 1.52),
    (0.0, 0.5142, None),  # 14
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
