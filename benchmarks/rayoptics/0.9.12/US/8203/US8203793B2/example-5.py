"""Camera lens, 11 elements, 24.6 mm, f/1.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 435.8  # nm
STOP = 15
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    18: (0.0, 2.60951e-05, 1.64693e-08, -1.72517e-10, 3.58053e-13, -4.95966e-16),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (98.467, 2.8, 1.83481),  # 1
    (36.54, 6.05, None),
    (73.179, 2.3, 1.741),
    (38.849, 7.74, None),
    (1019.549, 5.62, 1.6779),  # 5
    (-71.829, 3.59, None),
    (45.089, 5.15, 1.84666),
    (-484.645, 1.7, 1.497),
    (20.567, 7.0, None),
    (0.0, 5.13, None),  # 10
    (27.168, 6.21, 1.755),
    (-58.056, 0.15, None),
    (-7849.793, 1.61, 1.84666),
    (36.282, 5.1, None),
    (0.0, 5.26, None),  # 15
    (-15.475, 1.5, 1.84666),
    (84.296, 3.77, 1.755),
    (-47.177, 0.15, None),
    (-463.672, 7.53, 1.6516),
    (-20.922, 0.15, None),  # 20
    (-145.877, 3.85, 1.745),
    (-32.355, 37.955509, None),  # 22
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
