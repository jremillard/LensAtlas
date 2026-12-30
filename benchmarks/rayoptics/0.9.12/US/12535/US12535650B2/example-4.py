"""Camera lens, 7 elements, 33.08 mm, f/1.85. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    4: (-2.6885, -0.000104742, 5.62415e-07, -4.65789e-08, 2.52007e-09, -5.22231e-11, 3.79457e-13),
    5: (0.0, -0.000481826, -2.05447e-06, -4.94086e-08, 1.93962e-09, -6.95594e-11, 0.0),
    9: (0.0, -0.00045534, -4.28696e-06, 3.05739e-08, -4.04397e-09, 3.30442e-11, 0.0),
    10: (0.0, -0.000430569, 3.47076e-06, -7.9364e-08, 1.63383e-09, -1.90372e-11, 7.68428e-14),
    11: (0.0, 0.000525524, -7.46425e-06, 3.18527e-07, -4.06261e-09, 1.74226e-11, 2.64968e-14),
    12: (-0.776547, 0.000131469, 1.25454e-06, -2.88332e-08, 7.18099e-10, -5.93048e-12, 1.52782e-14),
    13: (0.0, -0.000576433, 8.17828e-06, -1.15678e-07, 9.44995e-10, -4.20503e-12, 5.71111e-15),
    14: (0.0, -0.00064462, 9.84059e-06, -1.34057e-07, 1.11603e-09, -5.29814e-12, 9.97952e-15),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (14.12, 1.5, 1.72825),  # 1
    (12.036, 4.92, 1.804),
    (39.963, 1.12, None),
    (11.035, 1.33, 1.6804),
    (7.194, 3.74, None),  # 5
    (0.0, 3.55, None),
    (-22.824, 1.45, 1.804),
    (-18.868, 0.84, None),
    (-23.27, 3.35, 1.6804),
    (-47.108, 1.0, None),  # 10
    (-9.509, 3.17, 1.5311),
    (-8.011, 0.2, None),
    (11.951, 2.92, 1.6155),
    (12.696, 11.887229, None),  # 14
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
