"""Fisheye lens, 12 elements, 8.6 mm, f/4.05. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.43  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    21: (0.0, -1.67951e-05, 4.16847e-08, -1.60921e-09, 7.97209e-12),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (62.0, 2.6, 1.883),  # 1
    (18.8, 15.34, None),
    (34.655, 1.8, 1.804),
    (16.78, 5.59, None),
    (-47.555, 1.71, 1.497),  # 5
    (13.587, 7.0, 1.8061),
    (-49.423, 2.42, None),
    (-20.234, 3.72, 1.883),
    (37.284, 7.19, None),
    (18.484, 2.0, 1.6727),  # 10
    (-60.38, 2.03, None),
    (0.0, 2.31, None),
    (-26.891, 1.3, 1.883),
    (10.356, 2.97, 1.5927),
    (-29.143, 0.81, None),  # 15
    (27.12, 4.6, 1.497),
    (-11.055, 1.49, 1.8061),
    (-248.175, 0.22, None),
    (84.255, 4.97, 1.497),
    (-13.797, 0.33, None),  # 20
    (108.923, 2.6, 1.58313),
    (-57.478, 40.017134, None),  # 22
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
