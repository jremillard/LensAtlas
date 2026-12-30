"""Wide-angle lens, 3 elements, 1 mm, f/3.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    2: (-0.899, 0.000977892, -0.00506002, -0.000674103),
    5: (0.0, 0.00154212, -0.00597042, -0.167049),
    6: (0.0, 0.0288841, -0.000418197, -0.000611254),
    7: (0.0, 0.00146958, 3.50809e-05, 8.51036e-06),
    8: (0.0, 0.0514758, 0.0149594, -9.56756e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (14.315, 0.43, 1.635),  # 1
    (0.722, 0.7, None),
    (0.0, 0.08, None),
    (0.0, 0.07, None),
    (4.325, 1.37, 1.5311),  # 5
    (-1.318, 0.14, None),
    (4.333, 0.92, 1.5311),
    (-2.231, 1.92, None),  # 8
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
