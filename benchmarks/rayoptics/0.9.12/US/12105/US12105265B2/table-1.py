"""Camera lens, 7 elements, 2.899 mm, f/1.83. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.15  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 0.0017141842, -1.4200034e-05, 7.4274515e-08, 0.0),
    4: (0.0, 0.0021344431, -1.0922261e-05, 8.6787095e-07, 5.7317018e-09),
    13: (0.048210538, -0.0008027797, 2.858659e-06, 9.3417374e-08, -6.1986286e-09),
    14: (0.41523018, -0.00048611796, -1.19598e-06, 5.0440347e-07, 9.9641583e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (23.14014, 1.218, 1.651),  # 1
    (8.89087, 5.659, None),
    (-10.0061, 1.358, 1.5831),
    (-14.15104, 0.609, None),
    (-31.25937, 0.629, 1.618),  # 5
    (4.37867, 1.269, None),
    (17.9224, 5.499, 1.8081),
    (-11.0551, 1.014, None),
    (0.0, 0.748, None),
    (11.77016, 1.45, 1.9591),  # 10
    (4.99876, 4.977, 1.5952),
    (-6.0539, 0.199, None),
    (5.62, 3.17, 1.5831),
    (6.67583, 1.702, None),
    (0.0, 0.4, 1.5168),  # 15
    (0.0, 1.056, None),
    (0.0, 0.5, 1.5168),
    (0.0, 0.55, None),  # 18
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
