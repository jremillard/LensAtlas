"""Wide-angle lens, 7 elements, 1.45 mm, f/1.43. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 550.0  # nm
STOP = 6
EPD = 0.073  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20, A22, A24, A26, A28, A30
    3: (-0.89947, -0.047723, 0.0089086, -0.082779, 0.070826, -0.033328, 0.011412, -0.0030959, 0.00063968, -9.1477e-05, 7.9268e-06, -2.992e-07, -5.7769e-09, 6.2442e-10, 2.8995e-13),
    4: (-4.1855, 1.508, -4.5377, 12.391, -27.171, 44.493, -53.657, 47.652, -31.15, 14.888, -5.116, 1.2239, -0.19207, 0.017591, -0.00070092),
    5: (4.7409, 0.02797, 0.30847, -1.7884, 7.1283, -19.368, 37.201, -51.528, 51.914, -37.998, 19.96, -7.3191, 1.776, -0.25587, 0.016545),
    6: (42.126, 0.079978, -0.10037, 0.53166, -0.79482, -2.0363, 12.641, -28.319, 35.38, -25.906, 10.404, -1.772, 0.00045202, 0.00033865, 2.7292e-05),
    9: (-2.7711, 0.0053794, -0.0050924, 0.0044442, -0.0024742, 0.00077941, -9.2079e-05, -1.7119e-05, 6.0586e-06, -4.6996e-07, 0.0, 0.0, 0.0, 0.0, 0.0),
    10: (-76.906, -0.18357, 0.0119, 0.12182, -0.1087, 0.046789, -0.011543, 0.0016396, -0.00012203, 3.5525e-06, 0.0, 0.0, 0.0, 0.0, 0.0),
    11: (-87.391, -0.20318, 0.063586, 0.075864, -0.085385, 0.039655, -0.010342, 0.0015658, -0.00012742, 4.2465e-06, 0.0, 0.0, 0.0, 0.0, 0.0),
    12: (-32.11, -0.081122, 0.093477, -0.063756, 0.030853, -0.010356, 0.0022912, -0.00031577, 2.4468e-05, -8.1331e-07, 0.0, 0.0, 0.0, 0.0, 0.0),
    13: (-6.462, -0.0046333, 0.013046, -0.010023, 0.0041351, -0.0010781, 0.00018733, -2.1503e-05, 1.4516e-06, -4.2653e-08, 0.0, 0.0, 0.0, 0.0, 0.0),
    14: (-64.51, 0.033502, -0.011046, 0.0073529, -0.0047946, 0.0017245, -0.00034263, 3.7942e-05, -2.1969e-06, 5.228e-08, 0.0, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (8.684, 0.441, 1.717),  # 1
    (2.731, 1.073, None),
    (0.983, 0.433, 1.5346),
    (0.623, 0.946, None),
    (4.26, 0.888, 1.6613),  # 5
    (7.652, 0.889, None),
    (-18.867, 1.272, 1.5928),
    (-1.978, 0.05, None),
    (4.117, 1.793, 1.5444),
    (-3.716, 0.03, None),  # 10
    (-4.481, 0.574, 1.661),
    (3.134, 0.341, None),
    (1.721, 1.351, 1.5444),
    (-9.894, 0.349, None),
    (0.0, 0.21, 1.5168),  # 15
    (0.0, 0.479, None),  # 16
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
