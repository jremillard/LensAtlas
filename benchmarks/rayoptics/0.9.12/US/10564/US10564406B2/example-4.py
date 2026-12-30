"""Endoscope objective, 6 elements, 0.647 mm, f/2.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.032  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, 0.16214, -0.071307, 0.052423),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (3.5668, 0.25, 1.8061),  # 1
    (0.6392, 0.3715, None),
    (2.2797, 0.9638, 2.0033),
    (0.0, 0.03, None),
    (0.0, 0.3, 1.523),  # 5
    (0.0, 0.03, None),
    (0.0, 0.045, None),
    (-1.1913, 0.5576, 2.0033),
    (-1.1881, 0.04, None),
    (3.5003, 0.6, 1.51633),  # 10
    (-2.2785, 0.04, None),
    (2.0606, 0.3, 1.92286),
    (0.7289, 0.65, 1.72916),
    (-2.9369, 0.2335, None),
    (0.0, 0.4, 1.51633),  # 15
    (0.0, 0.5, 1.5051),  # 16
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
