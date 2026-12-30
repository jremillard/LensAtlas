"""Camera lens, 4 elements, 1.14 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.057  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16, A17, A18, A19, A20
    3: (-1.0, 0.011113285, -0.0078243289, -0.00031953969, 8.575003e-05, 3.2922672e-05, 6.9102816e-06, 5.8585316e-07, -1.5125741e-07, -9.1916502e-08, -3.1565515e-08, -6.8139626e-09, -7.3284602e-10, 3.2628197e-10, 2.7752611e-10, 1.3556617e-10, 4.2263601e-11, 2.8703329e-12, -7.5778872e-12),
    4: (-1.0, 0.073767833, -0.034003523, 0.012020392, 0.009611766, 0.00084892814, -0.001225657, -0.00092571911, -0.0004848305, 0.0001865343, -2.3147216e-05, 5.595659e-05, -6.135039e-06, -2.6281426e-06, -6.7187873e-07, 5.9129031e-08, 2.6842531e-07, 2.6392422e-07, 2.1576211e-07),
    5: (-1.0, -0.025895496, 0.070436259, -0.014410001, 0.00029088794, 0.0038894779, 0.0015867149, 4.4417977e-06, -0.00029927081, -0.00017697892, -4.7630041e-05, 4.6490053e-05, 9.5788285e-07, -1.642981e-06, -2.4802545e-06, -1.9447676e-06, -1.2247259e-06, -2.715463e-07, 4.2258858e-07),
    6: (-1.0, 0.032682146, -0.059939646, 0.057156137, 0.11000451, 0.0061152205, -0.087500416, -0.056986103, -0.058655217, -0.020917184, 0.016062322, 0.13200323, 0.14549135, 0.031627017, -0.069400047, 0.16921584, -0.21987059, -0.96024239, 0.88070586),
    8: (-1.0000004, -0.038784081, -0.06619377, -0.26609879, 1.1806929, -0.93640408, -1.1771837, -0.13994775, 2.7508992, 2.657486, -2.418703, -4.4845308, -2.1773579, 1.4877129, 3.7827381, 8.2390345, 0.24455762, -19.020265, 10.361449),
    9: (-1.0, -0.075015455, 0.093342461, -0.074764506, -0.013819542, 0.02039497, 0.0088642109, -0.002804221, -0.0053962377, -0.0036506444, -0.00065442043, 0.00035812212, 0.00055149146, 0.00042539773, 0.00020124978, 3.7908012e-05, -2.597557e-05, -4.5639461e-05, 1.1767671e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (17.397, 1.3029, 1.7725),  # 1
    (4.4731, 2.341, None),
    (7.9473, 1.05, 1.53391),
    (1.0911, 0.6925, None),
    (1.8627, 2.2296, 1.614),  # 5
    (15.227, 0.22, None),
    (0.0, 0.2665, None),
    (-83.4063, 1.75, 1.53391),
    (-1.0853, 1.9, None),
    (0.0, 0.5, 1.5168),  # 10
    (0.0, 0.2163, None),  # 11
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


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
radius, thickness, index = ROWS[0]
out["f_element1"] = focal_length(build([(radius, thickness, index), (ROWS[1][0], 0.0, None)], first=1))
radius, thickness, index = ROWS[2]
out["f_element2"] = focal_length(build([(radius, thickness, index), (ROWS[3][0], 0.0, None)], first=3))
print(json.dumps(out))
