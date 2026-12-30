"""Wide-angle projection lens for reflective liquid crystal panels, screen at 845 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 1.0  # no value depends on it
DISTANCE = 845.0  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-0.97, 2.37021e-06, -4.34844e-09, 7.08935e-12, -6.47949e-15, 1.52778e-18),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (91.78096, 5.5, 1.4914),  # 1
    (30.0, 15.526601, None),
    (-174.79218, 5.5, 1.654852),
    (47.92606, 30.035094, None),
    (-692.00608, 10.0, 1.817727),  # 5
    (-96.46593, 27.308628, None),
    (198.52936, 10.0, 1.669311),
    (-219.20044, 38.228567, None),
    (0.0, 0.1, None),
    (61.02136, 10.0, 1.48749),  # 10
    (-329.08394, 8.80559, None),
    (-1943.42005, 10.0, 1.7985),
    (47.99384, 2.128741, None),
    (156.53712, 8.133669, 1.7545),
    (-90.96977, 37.694214, None),  # 15
    (57.65593, 13.443351, 1.590333),
    (-254.27776, 0.1, None),
    (0.0, 36.0, 1.5168),
    (0.0, 5.999753, None),  # 19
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["bf"] = focus(lens)
print(json.dumps(out))
