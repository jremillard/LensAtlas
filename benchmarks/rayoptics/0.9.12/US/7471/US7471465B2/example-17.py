"""Small fisheye lens, 5 elements, 0.49 mm, f/2.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.025  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    2: (-1.5263, 0.006589, -7.344e-06, -2.67e-06),
    4: (-1.1182, -6.208e-05, 0.002085, 0.0004408),
    6: (-0.3514, 0.006067, -0.006624, -0.002912),
    7: (0.6235, 0.01863, 0.0008991, -0.002315),
    10: (-1.1895, -0.03684, 0.6295, -2.398),
    11: (-1.7533, 0.2755, -0.2455, 0.9175),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (13.247, 0.7, 1.5251),  # 1
    (4.175, 2.505, None),
    (-198.488, 0.5, 1.5251),
    (3.255, 1.106, None),
    (-23.213, 0.6, 1.5251),  # 5
    (1.556, 0.61, None),
    (2.506, 5.288, 1.6073),
    (2.898, 0.05, None),
    (0.0, 0.05, None),
    (0.894, 1.93, 1.5251),  # 10
    (-1.095, 0.609, None),
    (0.0, 0.3, 1.5163),
    (0.0, 0.275, None),  # 13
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
