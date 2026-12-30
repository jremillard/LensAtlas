"""Camera lens, 3 elements, 4.3 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.22  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-19.8829, -0.0294376, -0.228908, 0.64959, -0.786874),
    3: (-7.14362, -0.255662, 0.20903, -0.126093, 0.0126205),
    4: (-1.87028, 0.0282005, 0.0598744, -0.0054601, -0.0524608),
    5: (-4.39021, 0.0636128, 0.00574008, 0.000100085, -0.00276199),
    6: (-4.01555, -0.000987994, -0.000988041, 0.000384284, -4.43128e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.05, None),  # 1
    (7.0, 1.3, 1.80572),
    (-1.491, 0.35, None),
    (-0.752, 0.9, 1.8331),
    (-2.196, 0.59, None),  # 5
    (3.434, 1.3, 1.5094),
    (94.939, 0.93, None),
    (0.0, 0.45, 1.51633),
    (0.0, 0.2, None),
    (0.0, 0.3, 1.51633),  # 10
    (0.0, 0.559416, None),  # 11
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
