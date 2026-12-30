"""Miniature camera lens, 4 elements, 4.73 mm, f/2.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.24  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-0.75705, -0.013807, -0.0047449, -0.0058954, 0.0, 0.0),
    2: (-0.32773, 0.021174, -0.018348, -0.00092797, 0.0, 0.0),
    3: (-9.2297, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (1.7265, -0.048532, 0.024816, -0.0084062, 0.0, 0.0),
    5: (-3.7962, -0.036315, 0.017952, -0.0016723, 0.0, 0.0),
    6: (-3.2952, -0.055633, 0.022733, -0.0039444, 0.00070793, 8.5142e-06),
    7: (-0.85943, 0.16489, -0.021445, -0.00055743, 0.0010533, -0.00016912),
    8: (-6.5293, 0.023376, -0.0023842, -0.0010895, 0.00021293, -1.3396e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.957, 1.05, 1.5318),  # 1
    (-2.662, 0.18, None),
    (-4.587, 0.64, 1.583),
    (2.754, 0.48, None),
    (5.445, 1.36, 1.5318),  # 5
    (-1.822, 0.91, None),
    (-0.859, 0.7, 1.5318),
    (-2.18, 0.2, None),
    (0.0, 0.3, 1.51633),
    (0.0, 0.299053, None),  # 10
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
out["bf"] = focus(lens)
print(json.dumps(out))
