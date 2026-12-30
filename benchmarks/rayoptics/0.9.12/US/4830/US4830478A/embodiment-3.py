"""Projection television lens, 100 mm F/1.1, embodiment 3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 1497.729  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (0.0, -5.0693e-07, -3.7053e-11, -8.4144e-15, 0.0, 0.0, 0.0, 0.0),
    3: (0.0, -1.8692e-09, -9.2103e-12, -5.1426e-14, 0.0, 0.0, 0.0, 0.0),
    9: (0.0, -6.4958e-07, 3.5222e-09, -2.3509e-12, 8.5944e-16, 8.7872e-20, 2.9566e-23, 4.2391e-27),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (128.81, 18.64, 1.491),  # 1
    (761.21, 18.51, None),
    (122.89, 11.14, 1.491),
    (4987.4, 10.48, None),
    (188.82, 5.21, 1.805),  # 5
    (75.89, 9.07, None),
    (86.19, 23.17, 1.62),
    (-93.34, 44.16, None),
    (-39.63, 3.49, 1.491),
    (0.0, 9.82, None),  # 10
    (0.0, 10.33, 1.536),
    (0.0, 0.0, None),  # 12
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
lens = build(ROWS, distance=DISTANCE)
out["image"] = focus(lens)
print(json.dumps(out))
