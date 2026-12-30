"""Wide-angle lens, 5 elements, 1.654 mm, f/2.23. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.083  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-8.1323, 0.67252, -1.2128, 2.2948, -3.4838, 3.9445, -3.1321, 1.6297, -0.49493, 0.065406),
    2: (-89.094, 0.88121, 0.62099, -19.746, 162.68, -750.62, 2139.6, -3702.7, 3573.1, -1473.4),
    3: (-70.412, 0.19551, -1.4851, 27.901, -586.28, 6583.0, -42022.0, 152680.0, -295430.0, 237260.0),
    4: (-0.46101, -0.21987, -3.2834, 45.211, -356.86, 1749.3, -5401.3, 10130.0, -10534.0, 4642.6),
    5: (-50.631, -0.69011, -2.2966, 17.893, -60.801, 117.1, -110.29, 3.1368, 71.799, -35.251),
    6: (-47.466, -0.0095994, -2.9725, 15.75, -49.198, 100.54, -133.52, 110.79, -52.057, 10.508),
    7: (-51.77, 0.5668, -2.1261, 6.4317, -13.821, 19.829, -18.541, 10.792, -3.534, 0.49655),
    8: (-2.032, 0.28143, -0.9769, 2.1904, -2.3879, 1.0265, 0.3311, -0.58602, 0.25463, -0.038983),
    9: (-3.8839, -0.16867, -0.91041, 2.9421, -4.787, 4.787, -3.0402, 1.1824, -0.25423, 0.02301),
    10: (-2.4703, -0.50255, 0.64942, -0.60561, 0.39057, -0.17223, 0.050239, -0.0092039, 0.00095326, -4.209e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-2.624, 0.303, 1.5444),  # 1
    (11.061, 0.664, None),
    (3.137, 0.695, 1.5444),
    (-1.137, 0.151, None),
    (-25.346, 0.21, 1.661),  # 5
    (2.759, 0.298, None),
    (-6.304, 0.753, 1.5444),
    (-0.879, 0.06, None),
    (0.976, 0.344, 1.661),
    (0.546, 0.499, None),  # 10
    (0.0, 0.21, 1.5168),
    (0.0, 0.379, None),  # 12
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
