"""Camera lens, 4 elements, 1 mm, f/5.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-0.9169, 1.4356, -2.6572, 2.2752, 26.15),
    2: (-1.1022, 0.8857, -1.573, -16.11, 114.55),
    6: (-3.203, 1.697, -7.9263, 24.798, -158.44),
    7: (-0.9055, 2.351, -3.186, 9.3429, 20.551),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-0.3891, 0.278, 1.58362),  # 1
    (-0.4371, 0.361, None),
    (0.0, 0.071, None),
    (56.8708, 0.627, 1.497),
    (-0.5918, 0.179, None),  # 5
    (-1.8076, 0.269, 1.58362),
    (-2.6742, 0.695, None),
    (0.0, 0.098, 1.5168),
    (0.0, 0.001615532, None),  # 9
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
