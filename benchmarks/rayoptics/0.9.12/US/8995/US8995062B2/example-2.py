"""Compact projection lens f/1.63, 21 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.0  # no value depends on it
DISTANCE = 1581.9  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    11: (79.18065, -5.3345517e-06, -1.4650323e-07, 7.6612097e-09, -1.0710697e-10, 8.5329239e-13, -2.6299795e-15),
    12: (0.0, 2.0717513e-05, 6.6712267e-08, 3.2677404e-09, -4.8692405e-11, 5.4074158e-13, -1.9477399e-15),
    16: (-154.734, 3.519e-05, 5.9947818e-07, -5.1800869e-09, 0.0, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (16.63376, 4.14386, 1.8348),  # 1
    (64.48508, 2.929387, None),
    (72.45859, 1.115806, 1.48749),
    (8.037915, 6.469202, None),
    (0.0, 2.291551, None),  # 5
    (-10.35458, 1.416593, 1.84665),
    (19.53878, 6.397807, 1.8348),
    (-17.31482, 0.524664, None),
    (44.97558, 4.543756, 1.8348),
    (-38.04864, 0.349776, None),  # 10
    (118.126, 5.0, 1.53116),
    (-34.68758, 3.38295, None),
    (0.0, 17.5, 1.5168),
    (0.0, 0.08, None),
    (0.0, 3.63, 1.5229),  # 15
    (-32.322, 2.0, None),
    (0.0, 0.7, 1.51633),
    (0.0, 0.0, None),  # 18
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
out["image"] = focus(lens)
out["m"] = magnification(lens)
print(json.dumps(out))
