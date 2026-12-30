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
    3: (-1.0, 0.0083544334, -0.0080399905, -0.00035020607, 8.1193344e-05, 3.2344606e-05, 6.877195e-06, 6.0019733e-07, -1.4322529e-07, -8.9092136e-08, -3.0753119e-08, -6.6083126e-09, -6.8752684e-10, 3.3445042e-10, 2.7847959e-10, 1.3546948e-10, 4.2162782e-11, 2.3311699e-12, -7.5846738e-12),
    4: (-1.0, 0.063399166, -0.0350758, 0.013113222, 0.010315832, 0.0011727031, -0.0010961944, -0.00088259714, -0.00047729, -0.00019213179, -3.2342815e-05, 4.6962341e-05, -6.135039e-06, -2.6281426e-06, -6.7187873e-07, 5.9129031e-08, 2.6842531e-07, 2.6392422e-07, 2.1576211e-07),
    5: (-1.0, -0.028151573, 0.067460203, -0.01605546, -0.00015235655, 0.0037908081, 0.0015626078, -5.3213384e-06, -0.00030216376, -0.00017250228, -3.6502972e-05, 6.2100923e-05, 9.5788285e-07, -1.642981e-06, -2.4802545e-06, -1.9447676e-06, -1.2247259e-06, -2.715463e-07, 4.2258858e-07),
    6: (-1.0, 0.026851062, -0.057769496, 0.074741896, 0.12817894, 0.0050708516, -0.12620216, -0.056986103, -0.058655217, -0.020917184, 0.016062322, 0.13200323, 0.14549135, 0.031627017, -0.069400047, 0.16921584, -0.21987059, -0.96024239, 0.88070586),
    8: (-0.99999767, -0.035604502, -0.069980713, -0.27259211, 1.173971, -0.94088045, -1.1762855, -0.12958015, 2.7508992, 2.657486, -2.418703, -4.4845308, -2.1773579, 1.4877129, 3.7827381, 8.2390345, 0.24455762, -19.020265, 10.361449),
    9: (-1.0, -0.070420978, 0.090961072, -0.076313938, -0.013456173, 0.021593858, 0.010028951, -0.0020630332, -0.0051599284, -0.0038565062, -0.00065442043, 0.00035812212, 0.00055149146, 0.00042539773, 0.00020124978, 3.7908012e-05, -2.597557e-05, -4.5639461e-05, 1.1767671e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (17.1, 1.4008, 1.755),  # 1
    (4.5647, 2.3838, None),
    (6.6675, 1.05, 1.53391),
    (1.0044, 0.9165, None),
    (2.0634, 2.2001, 1.6336),  # 5
    (84.3321, 0.247, None),
    (0.0, 0.318, None),
    (-53.9833, 1.7185, 1.53391),
    (-1.1917, 0.1324, None),
    (0.0, 0.7, 1.5168),  # 10
    (0.0, 2.0025, None),  # 11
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
