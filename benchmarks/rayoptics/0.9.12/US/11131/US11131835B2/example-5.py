"""Miniature camera lens, 5 elements, 3.93 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.2  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (-0.3269481, -0.01713211, 0.2965612, -1.06995, 2.317118, -2.842019, 1.867537, -0.51, 0.0, 0.0),
    3: (0.0, -0.1089584, 0.253616, -0.5498103, 1.029081, -1.20451, 0.729126, -0.1971849, 0.0, 0.0),
    4: (2.775376, -0.171185, 0.4454429, -0.5769788, 0.5079442, -0.08773472, -0.294266, 0.1675457, 0.0, 0.0),
    5: (-3.768602, -0.05887829, 0.5246716, -1.449662, 4.130582, -7.250711, 6.912092, -2.561335, 0.0, 0.0),
    6: (0.0, -0.1330637, -0.5244185, 3.353441, -14.34036, 40.53885, -74.42541, 84.63494, -53.56232, 14.1),
    7: (0.0, -0.1312209, 0.01731822, -0.4949485, 2.225565, -4.901903, 6.130849, -4.318377, 1.597757, -0.2436835),
    8: (0.0, 0.03296891, -0.1794857, 0.2916495, -0.3234608, 0.2341311, -0.1029298, 0.02644304, -0.00366584, 0.0002127615),
    9: (-5.746663, -0.1371439, 0.1665533, -0.2188715, 0.2474729, -0.1645036, 0.06297832, -0.01384223, 0.001626339, -7.919567e-05),
    10: (-0.8585841, -0.1435377, 0.02112538, 0.08785141, -0.07012476, 0.02644983, -0.005844995, 0.0007774442, -5.800774e-05, 1.873014e-06),
    11: (-8.108415, -0.1297728, 0.08904746, -0.04667161, 0.01762321, -0.004684242, 0.0008414419, -9.628775e-05, 6.31016e-06, -1.797687e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.4053, None),  # 1
    (1.3304, 0.6315, 1.544),
    (4.6353, 0.0854, None),
    (5.7178, 0.205, 1.671),
    (2.7845, 0.3812, None),  # 5
    (0.0, 0.2912, 1.661),
    (0.0, 0.4429, None),
    (-9.6211, 0.7331, 1.544),
    (-1.1825, 0.1555, None),
    (-4.4413, 0.5609, 1.535),  # 10
    (1.3938, 0.3, None),
    (0.0, 0.21, 1.517),
    (0.0, 0.554, None),  # 13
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
