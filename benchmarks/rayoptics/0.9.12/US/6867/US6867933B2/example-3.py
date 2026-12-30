"""Wide-angle lens for a digital camera that crops the picture, 6.2 mm, f/2, 84 degrees, example 3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.31  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -0.00355841, -8.15535e-05, 9.58815e-06, -1.80551e-07),
    2: (0.0, -0.0157568, 0.000238799, 2.99959e-05, -3.11617e-06),
    3: (0.0, -0.00409647, -0.000569021, 3.14238e-05, 1.53696e-07),
    4: (0.0, -0.000590371, -0.000513317, 3.31641e-05, -1.11499e-06),
    9: (0.0, -0.00356593, 0.000422577, -6.52306e-05, -1.20078e-06),
    10: (0.0, -0.0248066, 0.00254331, -0.000245458, 9.3949e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (24.489, 5.0, 1.493),  # 1
    (3.369, 2.09, None),
    (6.139, 1.259, 1.53048),
    (-9.886, 2.121, None),
    (0.0, 1.533, None),  # 5
    (5.529, 1.398, 1.7545),
    (-8.944, 1.0, 1.7985),
    (12.53, 2.032, None),
    (4.794, 1.966, 1.493),
    (5.264, 0.8, None),  # 10
    (0.0, 0.3, 1.5168),
    (0.0, 0.5, None),  # 12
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
