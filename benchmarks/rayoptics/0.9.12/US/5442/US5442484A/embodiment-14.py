"""Projection television lens with gap for a mirror, 41.02 mm F/4.5, embodiment 14. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    15: (102.0, -1.3592e-07, 5.44483e-11, 5.11768e-15, 4.24992e-18),
    16: (-2000.0, 3.95527e-07, 1.29353e-11, 2.57261e-14, 5.92184e-18),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (247.63993, 17.0, 1.6968),  # 1
    (869.53816, 0.1, None),
    (180.49687, 5.0, 1.61293),
    (59.1565, 21.82, None),
    (394.02309, 4.0, 1.63854),  # 5
    (71.68554, 93.0, None),
    (779.91992, 14.0, 1.80518),
    (-123.1069, 11.71, None),
    (0.0, 62.12, None),
    (-61.94791, 2.8, 1.80518),  # 10
    (132.49952, 25.5, 1.713),
    (-60.68283, 0.1, None),
    (128.0233, 24.23, 1.6779),
    (-144.33425, 0.12, None),
    (-545.16245, 3.58, 1.49154),  # 15
    (1525.448159, 20.0, None),
    (0.0, 71.0, 1.5168),
    (0.0, 16.50145, None),  # 18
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
