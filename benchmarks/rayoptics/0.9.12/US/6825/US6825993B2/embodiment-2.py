"""Wide-angle lens, 5 elements, 9 mm, f/4.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.45  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, 0.000286, 5.386e-07, 1.369e-07),
    3: (0.0, -0.0001341, -2.486e-05, 3.926e-06),
    9: (0.0, -0.001158, 1.107e-06, -1.023e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (11.163, 1.5, 1.5114),  # 1
    (4.2, 5.71, None),
    (5.0, 2.5, 1.5114),
    (5.871, 1.83, None),
    (0.0, 1.87, None),  # 5
    (8.596, 4.77, 1.77621),
    (-5.205, 1.4, 1.81264),
    (-38.184, 0.1, None),
    (8.81, 1.5, 1.5114),
    (8.918, 8.355793, None),  # 10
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
out["f_front"] = None  # this program cannot calculate it
print(json.dumps(out))
