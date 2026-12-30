"""Camera lens, 4 elements, 5.52 mm, f/2.85. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.28  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (-37.6833, -0.0458409, 0.0074123, 0.0, 0.0),
    5: (-16.8226, -0.0527385, 0.00710354, 0.00213133, 7.4654e-05),
    6: (3.16915, -0.0683856, 0.00512184, -0.000110503, -0.000156553),
    7: (-20.01, -0.00758354, -0.00461183, 0.000955984, -8.76261e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (3.003, 1.26, 1.7725),  # 1
    (-6.899, 0.5, 1.69895),
    (4.953, 0.98, None),
    (-3.378, 0.81, 1.49241),
    (-2.5, 0.14, None),  # 5
    (4.273, 1.0, 1.49241),
    (2.82, 0.61, None),
    (0.0, 0.5, 1.5168),
    (0.0, 0.996812, None),  # 9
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
# From surface 7, the last one with power, with the plates as thickness / index.
out["bf"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in ROWS[6:-1])
print(json.dumps(out))
