"""Miniature camera lens, 6 elements. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 0.18  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-1.112, 0.0708, 0.0585, -0.0509, 0.067),
    4: (3.763, 0.0502, 0.118, -0.203, 0.401),
    5: (-5.693, -0.132, -0.0225, 0.0521, -0.0212),
    8: (0.123, 0.0431, -0.0175, 0.045, -0.00243),
    9: (-5.282, -0.118, 0.089, -0.0209, 0.00165),
    12: (-10.0, 0.0307, -0.0315, 0.00773, -0.000659),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.263, 0.477, 1.51),  # 1
    (0.0, 0.4, 1.52),
    (0.0, 0.072, 1.6),
    (4.054, 0.601, None),
    (-2.887, 0.07, 1.6),  # 5
    (0.0, 0.401, 1.52),
    (0.0, 0.5, 1.6),
    (-1.499, 0.693, None),
    (-1.44, 0.07, 1.6),
    (0.0, 0.4, 1.52),  # 10
    (0.0, 0.457, 1.6),
    (-1100.42, 0.207, None),  # 12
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
lens = build(ROWS)
out["bf"] = focus(lens)
print(json.dumps(out))
