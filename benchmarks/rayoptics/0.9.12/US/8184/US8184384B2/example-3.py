"""Wide-angle lens, 4 elements, 1.05 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.052  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    4: (-0.9823, -0.0297, -0.0253, 0.0111, 0.00684, 0.00421, 0.000615, -0.000561, -0.000812),
    5: (-1.0, -0.0477, 0.0485, -0.0067, 0.00786, -0.00317, -0.00161, -0.000301, 0.000418),
    6: (-1.0, -0.102, 0.176, 0.149, -0.133, -0.402, -0.534, -0.0901, 2.22),
    8: (-1.0, -0.0683, 0.0165, 0.0262, 0.0256, -0.00268, -0.0316, -0.0296, 0.0465),
    9: (-1.0, -0.0437, 0.0931, -0.026, -0.0254, 0.00973, 0.00693, 0.00175, -0.00208),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (44.54, 2.0, 1.49),  # 1
    (25.0, 0.76, None),
    (200.0, 1.2, 1.53),
    (0.78, 1.61, None),
    (1.69, 2.12, 1.61),  # 5
    (7.58, 0.16, None),
    (0.0, 0.23, None),
    (4.29, 2.0, 1.53),
    (-1.22, 1.0, None),
    (0.0, 0.5, 1.52),  # 10
    (0.0, 0.52, None),  # 11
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, *terms],  # starts with r^1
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
# From surface 9, the last one with power, with the plates as thickness / index.
out["bf"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in ROWS[8:-1])
print(json.dumps(out))
