"""Projection television lens, 100 mm F/1.05, embodiment 10. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 1512.109  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (0.0, -1.1405e-07, 1.21e-10, -1.0955e-13, 0.0, 0.0, 0.0, 0.0),
    2: (0.0, 6.0573e-07, 1.3943e-10, -8.7685e-14, 0.0, 0.0, 0.0, 0.0),
    9: (0.0, 5.5773e-07, 3.1334e-09, -2.6303e-12, 8.1319e-16, 8.9559e-20, 3.0685e-23, 4.4281e-27),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (76.26, 14.82, 1.491),  # 1
    (149.49, 15.08, None),
    (112.53, 10.99, 1.62),
    (-753.53, 10.58, None),
    (1120.71, 3.43, 1.673),  # 5
    (63.99, 11.82, None),
    (83.05, 21.77, 1.62),
    (-96.77, 48.6, None),
    (-40.44, 3.43, 1.491),
    (0.0, 5.47, None),  # 10
    (0.0, 10.3, 1.536),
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
