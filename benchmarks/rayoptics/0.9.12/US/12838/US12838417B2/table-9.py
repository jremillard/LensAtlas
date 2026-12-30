"""Wide-angle lens, 6 elements, 2.3 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.11  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 0.0385, -0.00697, 0.00148, -0.000152),
    4: (0.0, 0.0649, -0.0152, 0.0117, 0.0),
    8: (0.0, -0.00165, 0.000346, -3.91e-05, 7.59e-06),
    9: (-4.19513, -0.0178, 0.00216, -0.000276, 1.78e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (5.343, 0.567, 1.697),  # 1
    (1.8, 1.225, None),
    (-5.095, 0.629, 1.667),
    (-16.447, 0.355, None),
    (0.0, 0.073, None),  # 5
    (-19.786, 2.238, 1.618),
    (-2.64, 0.572, None),
    (-7.276, 1.574, 1.533),
    (-2.96, 0.05, None),
    (4.785, 2.685, 1.55),  # 10
    (-4.785, 0.5, 2.104),
    (0.0, 1.873, None),
    (0.0, 0.21, 1.517),
    (0.0, 0.046, None),
    (0.0, 0.4, 1.517),  # 15
    (0.0, 0.004, None),  # 16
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
