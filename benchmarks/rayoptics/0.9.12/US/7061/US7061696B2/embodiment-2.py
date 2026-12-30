"""Camera lens, 3 elements, 4.08 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.2  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    2: (-5.0691, 3.4526e-06, 0.20632, 1.471e-07, -0.091075, 0.0, -0.0060637, 0.0, 0.0055267),
    3: (-10.6253, -2.0968e-05, 0.089873, -1.272e-06, 0.10112, 0.0, -0.041842, 0.0, 0.011947),
    4: (-5.6459, -0.0063881, -0.015025, -0.039507, 0.0030357, 0.0044661, 0.00056364, -0.0021898, 0.0018562),
    5: (-9.8133, 0.040299, 0.022634, -0.11799, 0.035353, 0.026899, -0.01212, -0.005071, 0.0024476),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.1, None),  # 1
    (1.4586, 1.2, 1.49023),
    (2.348, 0.81, None),
    (2.0914, 0.76, 1.49023),
    (2.7489, 1.3, None),  # 5
    (0.0, 0.6, 1.5168),
    (0.0, 0.004689619, None),  # 7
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, *terms],  # starts with r^1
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
