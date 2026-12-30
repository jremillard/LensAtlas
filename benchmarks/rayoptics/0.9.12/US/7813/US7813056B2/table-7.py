"""Wide-angle lens, 3 elements, 2.83 mm, f/2.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.14  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16, A17, A18
    3: (-3.75, -0.0102, -0.000398, -0.00813, 0.00364, 0.000477, -0.000338, -4.03e-07, 8.68e-06, 5.03e-07, 3.65e-07, 2.06e-07, 9.46e-08, 3.01e-08, -2.34e-10, -1.12e-08, -1.27e-08),
    4: (-0.7, 0.0244, 0.00431, -0.0034, 0.00315, -0.000882, 0.000271, -2.29e-05, -1.81e-05, -9.14e-06, -3.65e-06, -1.07e-06, -7.24e-08, 2.12e-07, 2.02e-07, 1.17e-07, 4.26e-08),
    6: (-36.2, 0.0382, -0.00631, 0.0017, 0.00141, 0.00203, 0.000167, -0.000328, -0.000513, 4.36e-06, -1.8e-06, -4.36e-06, -4.07e-06, -2.06e-06, 5.06e-07, 2.21e-06, 2.58e-06),
    7: (-3.78, -0.00898, 0.0143, -0.00863, 0.00351, -0.000252, 1.13e-05, -6.55e-06, 9.52e-07, -1.28e-06, -6.1e-07, -2.66e-07, -8.04e-08, -6.35e-09, 1.81e-08, 2.13e-08, 1.79e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (16.74, 2.03, 1.5168),  # 1
    (3.19, 3.16, None),
    (-3.42, 2.73, 1.58362),
    (-2.55, 0.67, None),
    (0.0, 0.03, None),  # 5
    (13.99, 3.21, 1.50869),
    (-4.21, 4.422521, None),  # 7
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
