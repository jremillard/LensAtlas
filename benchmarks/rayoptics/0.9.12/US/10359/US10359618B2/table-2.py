"""Objective for a stereo laparoscope, visible and near infrared, 10 elements, 2.3648 mm, f/2.219. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 0.12  # no value depends on it
DISTANCE = 81.942  # of the object

ASPHERES = {  # surface: K, A4, A6, A8
    2: (0.0, -0.00702237, -0.00162401, 4.20459e-05),
    3: (0.0, -0.00143579, 0.000213614, 0.00023927),
    12: (0.0, 3.44743e-05, -5.35069e-06, 1.32396e-05),
    15: (0.0, 0.00732039, 0.000369798, 4.06906e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (6.6733, 0.7945, 1.755),  # 1
    (2.0905235, 1.3512, None),
    (-13.6475472, 3.0131, 1.84666),
    (-6.7815, 0.6555, 1.456),
    (4.6671, 0.6272, None),  # 5
    (0.0, 0.2461, None),
    (4.1972, 2.5515, 1.52855),
    (-2.3834, 0.6555, 1.64049),
    (-5.0337, 0.2411, None),
    (5.0701, 2.9682, 1.456),  # 10
    (-3.1133, 0.6555, 1.65412),
    (6.4136092, 0.2458, None),
    (3.5418, 3.189, 1.52855),
    (-4.9165, 0.6555, 1.755),
    (-10.7926616, 0.492, None),  # 15
    (3.5446, 2.1853, 1.618),
    (5.1137, 0.7779, None),  # 17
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


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["magnification"] = magnification(lens)
lens = build(ROWS)
out["bfl"] = focus(lens)
print(json.dumps(out))
