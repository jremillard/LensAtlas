"""Miniature camera lens, 4 elements, 1.16 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.058  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16, A17, A18, A19, A20
    3: (-1.0, 0.007662489, -0.0080966037, -0.00035823215, 7.9657722e-05, 3.1995629e-05, 6.7910569e-06, 5.78439e-07, -1.4862589e-07, -9.0362838e-08, -3.1021938e-08, -6.6529205e-09, -6.8956263e-10, 3.373384e-10, 2.8039932e-10, 1.3635669e-10, 4.2519963e-11, 2.4642917e-12, -7.5372645e-12),
    4: (-1.0, 0.060524431, -0.035629737, 0.012930807, 0.01024209, 0.0011420452, -0.0011085655, -0.00088731349, -0.00047894484, -0.00019264718, -3.2480383e-05, 4.6924958e-05, -6.135039e-06, -2.6281426e-06, -6.7187873e-07, 5.9129031e-08, 2.6842531e-07, 2.6392422e-07, 2.1576211e-07),
    5: (-1.0, -0.031263508, 0.067112598, -0.01599054, -0.00011189915, 0.0038027565, 0.0015624927, -8.4499718e-06, -0.00030480438, -0.00017380119, -3.6610331e-05, 6.278084e-05, 9.5788285e-07, -1.642981e-06, -2.4802545e-06, -1.9447676e-06, -1.2247259e-06, -2.715463e-07, 4.2258858e-07),
    6: (-1.0, 0.026061875, -0.057974699, 0.075230168, 0.12911313, 0.0062069221, -0.12489403, -0.056986103, -0.058655217, -0.020917184, 0.016062322, 0.13200323, 0.14549135, 0.031627017, -0.069400047, 0.16921584, -0.21987059, -0.96024239, 0.88070586),
    8: (-0.999997631, -0.034846052, -0.070057188, -0.27371926, 1.1716935, -0.94435994, -1.1810022, -0.13557646, 2.7508992, 2.657486, -2.418703, -4.4845308, -2.1773579, 1.4877129, 3.7827381, 8.2390345, 0.24455762, -19.020265, 10.361449),
    9: (-1.0, -0.071390276, 0.089616114, -0.077301441, -0.014068471, 0.0212433, 0.0098405226, -0.0021562917, -0.0051993522, -0.0038667526, -0.00065442043, 0.00035812212, 0.00055149146, 0.00042539773, 0.00020124978, 3.7908012e-05, -2.597557e-05, -4.5639461e-05, 1.1767671e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (17.0207, 1.4234, 1.755),  # 1
    (4.5909, 2.3833, None),
    (6.2473, 1.05, 1.53391),
    (0.9751, 0.9405, None),
    (2.0638, 2.2114, 1.6336),  # 5
    (74.0465, 0.2382, None),
    (0.0, 0.3497, None),
    (-57.6314, 1.6222, 1.53391),
    (-1.1976, 0.1324, None),
    (0.0, 0.7, 1.5168),  # 10
    (0.0, 2.0267, None),  # 11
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
