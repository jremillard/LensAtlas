"""Miniature camera lens, 3 elements, 5.19 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 0.26  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    3: (-19.0304, 0.0, -0.1655, 0.0, 0.0063197, 0.0, 0.0045407, 0.0, 0.0009546),
    4: (-1.705, 0.0, -0.018965, 0.0, -0.047, 0.0, 0.0030359, 0.0, 0.0032408),
    5: (-1.3226, -0.060937, 0.03472, -0.092292, -0.0033102, 0.024522, 0.00016054, 0.00099774, -0.0017452),
    6: (-1.7561, -0.054837, -0.19481, 0.132, -0.014537, -0.018179, 0.0079283, -0.0010772, 3.8945e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (3.574, 1.4, 1.713),  # 1
    (13.004, 1.1, None),
    (-2.4725, 1.3, 1.50869),
    (-1.0202, 0.1, None),
    (-51.7886, 0.7, 1.50869),  # 5
    (1.6454, 1.86, None),
    (0.0, 0.8, 1.5168),
    (0.0, 0.018165, None),  # 8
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
