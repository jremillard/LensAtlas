"""Near-infrared lens, 3 elements, 2.5631 mm, f/2.19. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.13  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    2: (0.0, -0.054, 0.0294, -0.662, 1.39, -10.1, 37.6, -57.8),
    3: (0.0, -0.205, -0.869, 1.55, -3.56, 1.05, 0.0, 0.0),
    4: (0.0, -0.257, -1.43, 10.1, -29.7, 47.0, -35.3, 0.0),
    5: (2.402905, -0.152, 1.41, -2.79, 6.42, -5.4, 2.34, 0.0),
    6: (-0.62102, -0.982, 0.959, -0.671, 0.246, -0.00659, -0.0121, 0.0),
    7: (-4.03413, -0.511, 0.591, -0.508, 0.271, -0.0823, 0.0105, 0.000179),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.1275, None),  # 1
    (1.190429, 0.51, 1.6175),
    (11.50411, 0.25357, None),
    (-1.25471, 0.524634, 1.6175),
    (-1.50217, 0.572298, None),  # 5
    (1.274121, 0.35, 1.6175),
    (0.859237, 0.36, None),
    (0.0, 0.21, 1.5115),
    (0.0, 0.3, None),  # 9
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
