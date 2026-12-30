"""Miniature camera lens, 5 elements, 3.4 mm, f/2.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 0.17  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (0.0, -0.067978, -0.032804, 0.01005, -0.030573, -0.051158, 0.0),
    3: (0.0, -0.0036157, -0.012099, 0.073756, -0.050973, 0.0, 0.0),
    4: (0.0, -0.16294, 0.033588, 0.024544, -0.020507, 0.0, 0.0),
    5: (0.0, -0.13742, 0.051578, -0.010648, -5.4254e-06, 0.0, 0.0),
    6: (0.0, 0.05724, 0.053561, -0.022879, 0.0032595, 0.0, 0.0),
    7: (0.0, -0.0082418, 0.0084624, 0.00060369, -0.00045122, 0.0, 0.0),
    8: (0.0, 0.026945, -0.0037827, -0.001394, 0.0002028, 0.0, 0.0),
    9: (-4.9498, 0.0042686, 0.0074616, -0.0024629, -0.00013531, 0.00011389, 0.0),
    10: (0.0, -0.063698, -0.0074412, 0.0037294, -0.00055161, 0.0, 0.0),
    11: (-4.2826, -0.037388, 0.0041846, -0.00033903, 7.2894e-05, -1.5714e-05, 1.0847e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.0, None),  # 1
    (-13.678, 1.01, 1.531),
    (-1.393, 0.174, None),
    (64.869, 0.42, 1.632),
    (3.472, 0.437, None),  # 5
    (-1.833, 0.8, 1.531),
    (-2.112, 0.08, None),
    (-16.377, 0.85, 1.531),
    (-1.245, 0.08, None),
    (3.752, 0.6, 1.583),  # 10
    (1.027, 0.455, None),
    (0.0, 0.3, 1.517),
    (0.0, 0.885, None),  # 13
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
