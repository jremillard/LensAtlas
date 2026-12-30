"""Near-infrared lens, 4 elements, 3.9999 mm, f/2.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.2  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    2: (0.0, -0.00389, -0.324, 0.165),
    3: (0.0, -0.182, 0.305, 0.0),
    4: (0.0, -0.429, 1.03, 0.0),
    5: (0.0, -0.664, 0.464, 0.0),
    6: (0.0, -2.18, 5.19, 0.0),
    7: (0.0, -3.57, 8.84, 0.0),
    8: (0.0, -6.9, -8.21, 0.0),
    9: (0.0, -4.59, 15.3, -26.5),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.317, None),  # 1
    (1.09, 0.586, 1.6175),
    (-10.1, 0.05, None),
    (1.69, 0.315, 1.6175),
    (1.15, 0.382, None),  # 5
    (169.0, 0.24, 1.6175),
    (0.716, 0.278, None),
    (-1.45, 0.24, 1.6175),
    (18.9, 0.1, None),
    (0.0, 0.21, 1.5085),  # 10
    (0.0, 0.3, None),  # 11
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
