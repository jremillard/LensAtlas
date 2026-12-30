"""Wide projection television lens with a cooled tube, 101.2 mm F/1.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.1  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 943.268  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -2.5396e-07, 2.2757e-13, -2.1205e-15, -9.044e-19),
    6: (0.0, -1.5389e-09, -2.5521e-11, 9.2353e-15, -6.0222e-18),
    7: (-1.0, -1.695e-06, -4.0698e-10, 3.1136e-13, -4.64e-17),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (143.454, 11.0, 1.4938),  # 1
    (-1542.254, 68.0, None),
    (116.976, 20.0, 1.62286),
    (-110.914, 2.87, None),
    (-89.375, 5.0, 1.59501),  # 5
    (-127.071, 58.8, None),
    (-48.609, 5.0, 1.4938),
    (0.0, 5.0, 1.45),
    (0.0, 8.0, 1.51872),  # 9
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
