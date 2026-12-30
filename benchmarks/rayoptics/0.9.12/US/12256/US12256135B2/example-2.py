"""Camera lens, 7 elements, 17.2 mm, f/2.06. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.86  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    9: (0.0, -0.00184389, -0.000116302, 4.41572e-06, 1.25231e-07, -7.95831e-09, 0.0),
    10: (0.0, -0.00102522, -0.000131968, 8.52375e-06, -9.50218e-08, -2.02084e-09, 0.0),
    11: (0.0, 0.00516315, -0.000354315, 2.68121e-05, -1.19044e-06, 2.36728e-08, 0.0),
    12: (0.0, 0.00170854, -8.20838e-05, 4.87853e-06, -1.77527e-07, 2.49283e-09, 0.0),
    13: (-9.97557, -0.00135719, 1.42774e-05, 8.1911e-07, -4.84714e-08, 9.59127e-10, -6.48919e-12),
    14: (-20.8501, -0.000941503, -1.72682e-05, 1.41035e-06, -4.48295e-08, 6.50318e-10, -3.78611e-12),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (8.535, 1.78, 1.72916),  # 1
    (54.576, 1.59, None),
    (1116.973, 0.5, 1.76182),
    (15.804, 1.18, None),
    (0.0, 1.0, None),  # 5
    (-16.891, 0.5, 1.6398),
    (5.764, 2.04, 1.90043),
    (-19.006, 0.33, None),
    (9.018, 0.55, 1.6155),
    (6.674, 2.94, None),  # 10
    (-4.712, 1.8, 1.6707),
    (-6.144, 0.16, None),
    (8.031, 1.93, 1.5311),
    (10.796, 5.219045, None),  # 14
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
