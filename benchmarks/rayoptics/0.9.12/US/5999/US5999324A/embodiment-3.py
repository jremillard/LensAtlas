"""Camera lens, 6 elements, 6.2 mm, f/3.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.31  # no value depends on it

ASPHERES = {  # surface: K, A2, A4, A6, A8, A10
    2: (0.0, 0.15479, 0.0025578, 6.5957e-05, 3.0586e-06, 1.5978e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (9.168, 0.434, 1.58313),  # 1
    (221.093, 4.156, None),
    (6.633, 1.427, 1.7859),
    (-28.421, 1.613, None),
    (0.0, 1.117, None),  # 5
    (-4.272, 0.434, 1.84666),
    (12.396, 0.124, None),
    (-81.56, 1.0, 1.79952),
    (-4.425, 0.0, None),
    (121.374, 1.0, 1.7859),  # 10
    (-8.077, 2.0, None),
    (0.0, 4.3, 1.5168),
    (0.0, 2.0, None),
    (0.0, 1.1, 1.5168),
    (-10.767, 0.99316, None),  # 15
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
                coefs=[*terms],  # starts with r^2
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
