"""Wide-angle lens, 3 elements, 2.48 mm, f/2.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.13  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16, A17, A18
    3: (-3.57, -0.00939, -0.0077, -0.00853, 0.00362, 0.000481, -0.000332, 4.96e-07, 8.2e-06, -1.67e-07, 4.05e-07, 1.87e-07, 8.51e-08, 3.89e-08, -9.86e-09, -8.08e-09, -4.38e-10),
    4: (-0.629, 0.00769, 0.00761, -0.00443, 0.0029, -0.000914, 0.000278, -1.14e-05, -8.4e-06, -2.67e-06, 2.78e-07, 1.07e-06, 9.45e-07, 5.94e-07, 2.53e-07, 1.21e-08, -1.13e-07),
    6: (-29.3, 0.0167, -0.0075, 0.00185, 0.0013, 0.0019, 6.61e-05, -0.000398, -0.000558, -2.34e-05, -1.8e-05, -1.32e-05, -8.4e-06, -3.79e-06, 2.13e-07, 2.66e-06, 3.36e-06),
    7: (-3.5, -0.0134, 0.00459, -0.0101, 0.00341, -0.000255, 9.44e-06, -7.44e-06, 7.54e-07, -1.31e-06, -6.06e-07, -2.51e-07, -8.62e-08, -1.8e-08, 6.65e-09, 1.25e-08, 1.17e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (6.77, 0.46, 1.5168),  # 1
    (2.01, 2.63, None),
    (-4.52, 2.0, 1.58362),
    (-2.53, 0.57, None),
    (0.0, 0.11, None),  # 5
    (-233.44, 1.64, 1.50869),
    (-2.74, 4.418036, None),  # 7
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
