"""Projection lens of a rangefinder, 2 elements, 10.15 mm, f/1.13. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 900.0  # nm
STOP = 1  # not given in the patent
EPD = 0.51  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    1: (-1.532, -0.00019713, -2.1883e-06, -7.8732e-08),
    6: (-0.0672, 0.001601, -7.711e-06, 2.297e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (11.183, 1.9, 1.48536),  # 1
    (-100.0, 0.2, None),
    (0.0, 9.0, 1.48536),
    (0.0, 0.2, None),
    (100.0, 2.34, 1.48536),  # 5
    (-5.665, 5.623089, None),  # 6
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


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
