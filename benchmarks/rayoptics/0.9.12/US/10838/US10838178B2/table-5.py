"""Wide-angle lens, 6 elements, 1.141 mm, f/2.03. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.057  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.0, 0.026676, -0.010209, 0.0010479, -3.0852e-05, 0.0),
    4: (-0.93475, 0.051838, 0.041801, -0.031133, 0.0045934, 0.0),
    5: (0.0, 0.017838, 0.0088928, 0.00080868, -0.00047925, 0.0),
    6: (0.0, 0.012215, 0.020462, -0.011497, 0.004118, 0.0),
    8: (0.0, 0.031883, -0.028153, 0.017771, -0.0047762, 0.0),
    9: (0.0, 0.14297, -0.0068417, -0.057196, 0.05084, 0.0),
    10: (0.0, -0.030498, 0.064712, -0.10065, 0.051699, 0.0),
    11: (0.0, -0.12664, 0.076139, -0.031469, 0.005864, 0.0),
    12: (0.0, -0.044685, 0.0096822, -0.0014143, -0.00013653, 0.0),
    13: (-0.36435, 0.042085, 0.0073373, -0.0063796, 0.0026052, -0.00039458),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (17.937, 1.3, 1.589),  # 1
    (3.263, 2.15, None),
    (10.352, 0.7, 1.544),
    (1.324, 1.26, None),
    (-243790.064, 1.1, 1.64),  # 5
    (-3.694, 0.872, None),
    (0.0, 0.116, None),
    (2.851, 1.424, 1.544),
    (-1.278, 0.1, None),
    (-1.733, 0.6, 1.64),  # 10
    (2.432, 0.155, None),
    (2.215, 1.479, 1.544),
    (-2.188, 1.04, None),
    (0.0, 0.7, 1.5168),
    (0.0, 0.3, None),  # 15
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
