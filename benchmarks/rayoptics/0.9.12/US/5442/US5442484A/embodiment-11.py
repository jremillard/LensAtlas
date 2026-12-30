"""Projection television lens with gap for a mirror, 41.02 mm F/4.5, embodiment 11. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    15: (102.60548, 3.26666e-08, 7.6066e-11, 1.05266e-14, 9.18507e-18),
    16: (-2000.0, 4.0805e-07, 5.35449e-11, 4.45331e-14, 5.17802e-18),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (207.13526, 18.0, 1.6968),  # 1
    (758.25591, 0.1, None),
    (185.17029, 5.0, 1.61293),
    (58.1406, 22.16, None),
    (469.20601, 4.0, 1.63854),  # 5
    (71.34215, 95.0, None),
    (278.16884, 14.0, 1.69894),
    (-115.96523, 3.31, None),
    (0.0, 58.35, None),
    (-57.07889, 5.68, 1.84666),  # 10
    (186.26313, 26.16, 1.6968),
    (-57.43884, 0.1, None),
    (123.85803, 23.0, 1.62299),
    (-141.04934, 0.1, None),
    (-508.72473, 3.0, 1.49154),  # 15
    (-1162.01899, 20.0, None),
    (0.0, 71.0, 1.5168),
    (0.0, 16.38119, None),  # 18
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
