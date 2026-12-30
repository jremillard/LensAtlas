"""Miniature camera lens, 5 elements, 5.956 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.3  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-0.30622698, -0.008631537, -0.0029322827, -0.28236519, 0.36582042, -0.42487703, -0.22631039, -0.020344291),
    2: (8.99999999993e-06, 0.010299728, -0.033338883, -0.35854402, -0.21599412, -0.44977846, 2.560014, -1.9687116),
    4: (8.8073731, 0.41860316, 0.24161475, -0.7608367, -0.77068397, 0.27743135, 2.0383002, 0.74259109),
    5: (2.1182039, 0.46995645, 1.5149631, -2.710144, 13.698992, -38.132984, 51.107685, -27.851932),
    6: (-0.38118379, -0.19777356, 1.5104859, -1.5044509, 1.4799995, 18.815842, -116.54772, 179.61509),
    7: (-2.09999999945e-07, -0.13815608, 0.82457564, -0.49516542, 2.311941, -15.309306, 26.135941, -10.762516),
    8: (-0.67741896, -0.072840681, 0.15663313, 0.098367802, -0.27569022, 0.17783105, -0.049261478, 0.0039419268),
    9: (-3.629201, 0.11379689, -0.017291781, 0.029845655, 0.00017970251, -0.021611961, 0.0040098433, 0.0014790761),
    10: (-15.000002, -0.044092972, 0.099278653, -0.07792245, 0.02096782, 0.0046775947, -0.00091757326, -0.00042752923),
    11: (-0.86999414, -0.1831523, 0.13758774, -0.09054224, 0.042054637, -0.013115957, 0.0027031329, -0.00019876871),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.12444, 0.546, 1.54488),  # 1
    (252.97534, 0.03, None),
    (0.0, 0.069, None),
    (-18.78836, 0.227, 1.63351),
    (2.25616, 0.243, None),  # 5
    (506.45581, 0.253, 1.63351),
    (4.3656, 0.506, None),
    (-99.83715, 0.506, 1.63351),
    (-1.70702, 0.1, None),
    (-2.17464, 0.253, 1.54488),  # 10
    (3.61429, 0.5, None),
    (0.0, 0.3, 1.51633),
    (0.0, 1.74, None),  # 13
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
