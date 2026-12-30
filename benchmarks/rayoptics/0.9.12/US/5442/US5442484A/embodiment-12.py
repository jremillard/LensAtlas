"""Projection television lens with gap for a mirror, 41.01 mm F/4.5, embodiment 12. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    15: (102.380758, 3.49514e-08, 7.60766e-11, 1.02687e-14, 9.26386e-18),
    16: (-2000.0, 4.03383e-07, 5.5904e-11, 4.61159e-14, 5.54591e-18),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (218.4884, 17.0, 1.6968),  # 1
    (1028.03053, 0.1, None),
    (196.0458, 5.0, 1.61293),
    (57.99843, 21.5, None),
    (425.30204, 4.0, 1.63854),  # 5
    (68.23706, 95.0, None),
    (240.48781, 14.0, 1.69894),
    (-121.43348, 3.31, None),
    (0.0, 60.91, None),
    (-56.74421, 3.91, 1.84666),  # 10
    (192.38945, 26.0, 1.6968),
    (-57.8563, 0.1, None),
    (120.39684, 23.0, 1.62299),
    (-141.16501, 0.1, None),
    (-510.31629, 3.0, 1.49154),  # 15
    (-1065.78653, 20.0, None),
    (0.0, 71.0, 1.5168),
    (0.0, 16.39123, None),  # 18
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
