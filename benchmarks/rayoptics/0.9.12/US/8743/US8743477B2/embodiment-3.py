"""Miniature camera lens, 6 elements, 3.48 mm, f/2.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.17  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-0.42343, -0.044917, 0.20406, -0.096045, -0.9036, 1.84, -1.1799),
    3: (-17.761, -0.23813, 0.74364, -1.1701, 0.15988, 0.38972, -0.18065),
    4: (-6.0404, -0.1945, 0.60458, -1.1631, -0.5264, 2.952, -3.067),
    5: (-2.9197, -0.13452, 0.19684, -0.46227, 0.24408, -0.20902, 0.063386),
    6: (-2.1551, -0.1302, -0.053444, -0.046658, -0.076409, 0.13139, -0.0098318),
    7: (2.4569, -0.01553, -0.16069, 0.0089064, -0.0024298, 0.044767, -0.0013558),
    8: (-1.6157, 0.41773, -0.61878, 0.78172, -0.63871, 0.33353, -0.097968),
    9: (-2.3085, 0.16131, -0.17089, 0.24154, -0.16706, 0.058113, -0.0088904),
    10: (-9.831, -0.19951, 0.16315, -0.076948, 0.0076165, 0.0039238, -0.00038076),
    11: (-4.6649, -0.038207, 0.0039839, 0.076944, -0.055566, 0.01488, -0.0014083),
    12: (-30.0, -0.040856, 0.026904, -0.0051778, 0.00020291, 2.9184e-05, -1.9508e-06),
    13: (-9.0658, -0.058294, 0.019113, -0.0049499, 0.00075252, -4.9483e-05, -6.9932e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.11, None),  # 1
    (2.132, 0.328, 1.57),
    (1.94, 0.077, None),
    (1.182, 0.312, 1.57),
    (1.625, 0.207, None),  # 5
    (4.486, 0.544, 1.544),
    (-3.669, 0.156, None),
    (-0.908, 0.371, 1.65),
    (-1.677, 0.076, None),
    (4.921, 0.788, 1.544),  # 10
    (-1.042, 0.164, None),
    (-4.213, 0.352, 1.544),
    (1.229, 0.8, None),
    (0.0, 0.3, 1.517),
    (0.0, 0.414, None),  # 15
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
