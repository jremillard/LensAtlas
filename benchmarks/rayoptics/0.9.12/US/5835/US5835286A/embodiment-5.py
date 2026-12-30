"""Camera lens, 8 elements, 50.5 mm, f/1.46. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -3.469e-06, -5.3788e-09, 3.4127e-12, -9.0336e-15),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (48.1869, 1.9, 1.53113),  # 1
    (37.4228, 0.1, None),
    (28.0189, 11.4661, 1.80518),
    (24.3263, 2.3008, None),
    (39.6527, 1.9, 1.80518),  # 5
    (19.4442, 7.2822, 1.618),
    (127.9057, 2.746, None),
    (0.0, 2.9687, None),
    (-103.1902, 1.9962, 1.59551),
    (30.4862, 5.8361, 1.7725),  # 10
    (-690.9782, 0.1, None),
    (74.4967, 9.1718, 1.7725),
    (-48.7209, 22.975, None),
    (-21.984, 1.9, 1.48749),
    (-136.2105, 7.058629, None),  # 15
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
