"""Miniature camera lens, 6 elements, 1.2 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.061  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16
    1: (0.19837, 0.0, -0.49132, 0.0, -0.8943, 0.0, -2.2816, 0.0, -1356.3, 0.0, -2672.3, 0.0, 236750.0, 0.0, -2156600.0),
    2: (10.0, 0.0, -3.0435, 0.0, 77.673, 0.0, -1264.4, 0.0, 2530.4, 0.0, 53038.0, 0.0, -374400.0, 0.0, 618790.0),
    3: (10.0, 0.001288, -1.2102, -30.286, 473.85, -2073.3, 4658.4, -9969.3, 14429.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (0.80563, 0.28821, -5.171, 33.561, 1.1792, -110.24, -110.7, -1065.5, 5881.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (0.0, -0.57905, 2.3525, -33.534, 82.915, 14.912, -262.16, -483.87, 1265.3, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    6: (10.279, -0.1426, -5.204, 19.446, -27.764, -121.9, 218.54, 1126.6, -2659.1, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    7: (0.0, -1.4238, 0.62458, -15.82, 133.34, 76.757, -2537.5, 7682.7, -7874.1, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    8: (10.0, -0.53214, -9.5072, 36.577, -30.523, -15.429, 55.758, -17.532, -34.706, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    9: (10.249, 0.69918, 3.8789, -19.715, -2.3611, 121.32, -190.89, -187.88, 113.27, 1373.4, -1432.8, 0.0, 0.0, 0.0, 0.0),
    10: (0.0, -0.91388, 11.04, -13.792, -29.84, 29.165, 46.843, 20.327, -36.439, -191.32, 167.58, 0.0, 0.0, 0.0, 0.0),
    11: (-12.0, 0.0, -4.0942, 0.0, 14.991, 0.0, -16.541, 0.0, -8.2848, 0.0, 15.871, 0.0, 0.95813, 0.0, 0.0),
    12: (-4.4287, -0.59503, -3.0076, 9.1644, -9.5689, 0.9516, -4.7568, 16.317, -2.8969, -12.154, 5.3503, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.478, 0.223, 1.535),  # 1
    (33.487, 0.02, None),
    (-8.266, 0.079, 1.636),
    (1.256, 0.106, None),
    (1.327, 0.121, 1.535),  # 5
    (2.072, 0.077, None),
    (-1.218, 0.099, 1.636),
    (-1.638, 0.074, None),
    (2.768, 0.131, 1.535),
    (6.329, 0.045, None),  # 10
    (0.422, 0.186, 1.535),
    (0.301, 0.124, None),
    (0.0, 0.027, 1.518),
    (0.0, 0.151, None),  # 14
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
print(json.dumps(out))
