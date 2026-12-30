"""Wide-angle lens, 3 elements, 2.22 mm, f/2.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.11  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16, A17, A18
    3: (-3.57, -0.00309, -0.00754, -0.00863, 0.00361, 0.00048, -0.000333, 4.87e-07, 8.2e-06, -1.67e-07, 4.05e-07, 1.87e-07, 8.51e-08, 3.89e-08, -9.86e-09, -8.08e-09, -4.38e-10),
    4: (-0.621, 0.0103, 0.00717, -0.00438, 0.00292, -0.000912, 0.000278, -1.14e-05, -8.4e-06, -2.67e-06, 2.78e-07, 1.07e-06, 9.45e-07, 5.94e-07, 2.53e-07, 1.21e-08, -1.13e-07),
    6: (-29.3, 0.017, -0.0068, 0.00186, 0.0013, 0.0019, 6.6e-05, -0.000398, -0.000558, -2.34e-05, -1.8e-05, -1.32e-05, -8.4e-06, -3.79e-06, 2.13e-07, 2.66e-06, 3.36e-06),
    7: (-3.47, -0.0122, 0.00473, -0.01, 0.00343, -0.000254, 9.56e-06, -7.44e-06, 7.54e-07, -1.31e-06, -6.06e-07, -2.51e-07, -8.62e-08, -1.8e-08, 6.65e-09, 1.25e-08, 1.17e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (22.75, 1.05, 1.5168),  # 1
    (2.26, 3.04, None),
    (-4.88, 2.0, 1.58362),
    (-2.58, 0.65, None),
    (0.0, 0.0, None),  # 5
    (-134.88, 1.85, 1.50869),
    (-2.67, 4.389404, None),  # 7
]


def build(table, distance=1e10, first=1):
    """first: number of the first row in the lens."""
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
        if first + i - 1 in ASPHERES:
            conic, *terms = ASPHERES[first + i - 1]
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
radius, thickness, index = ROWS[0]
out["f_element1"] = focal_length(build([(radius, thickness, index), (ROWS[1][0], 0.0, None)], first=1))
out["bf"] = focus(lens)
print(json.dumps(out))
