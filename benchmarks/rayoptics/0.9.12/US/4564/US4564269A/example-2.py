"""Wide projection television lens with a cooled tube, 103.9 mm F/1.11. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.1  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 940.1061  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -1.4167e-07, -2.2352e-11, 9.7419e-15, -1.9587e-18),
    6: (0.0, 1.6171e-07, -1.7475e-10, 5.9843e-14, -1.3108e-17),
    7: (-1.0, -2.28e-06, 1.9485e-10, -6.5121e-14, 1.2473e-17),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (223.029, 11.0, 1.4938),  # 1
    (-491.036, 90.0, None),
    (93.718, 24.0, 1.62286),
    (-110.115, 3.0, None),
    (-87.097, 5.0, 1.59501),  # 5
    (-144.756, 56.0, None),
    (-48.366, 5.0, 1.4938),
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
