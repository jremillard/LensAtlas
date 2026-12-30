"""Wide-angle lens, 4 elements, 1.03 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.051  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    4: (-0.9631, -0.0304, -0.0219, 0.0126, 0.00754, 0.00417, 0.000423, -0.000752, -0.000925),
    5: (-1.0, -0.043, 0.0493, -0.00593, 0.00809, -0.00327, -0.0018, -0.000395, 0.000462),
    6: (-1.0, -0.0933, 0.209, 0.14, -0.201, -0.521, -0.576, 0.233, 2.68),
    8: (-1.0, -0.0609, 0.01, 0.0248, 0.036, 0.0167, -0.0161, -0.0391, -0.0139),
    9: (-1.0, -0.0467, 0.0898, -0.0223, -0.0235, 0.0101, 0.0067, 0.00166, -0.00174),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 1.2, 1.58),  # 1
    (500.0, 0.15, None),
    (200.0, 1.2, 1.53),
    (0.77, 1.62, None),
    (1.65, 2.12, 1.61),  # 5
    (6.78, 0.15, None),
    (0.0, 0.22, None),
    (3.91, 2.0, 1.53),
    (-1.2, 1.0, None),
    (0.0, 0.5, 1.52),  # 10
    (0.0, 0.48, None),  # 11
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
