"""Miniature camera lens, 2 elements. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.084  # no value depends on it
DISTANCE = 400.0  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-2.8383, 2.1438, -10.7091, 110.5179, -405.4218),
    3: (1.6852, 1.1168, -8.4046, 130.3444, -322.2342),
    4: (-6.214, -0.7992, -3.9445, 24.3002, -57.772),
    5: (-4.2374, -0.3639, -1.7585, 4.6444, -5.0542),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.04, None),  # 1
    (0.61, 0.39, 1.53),
    (1.16, 0.46, None),
    (2.34, 0.4, 1.58),
    (3.98, 0.06, None),  # 5
    (0.0, 0.21, 1.52),
    (0.0, 0.05, None),
    (0.0, 0.4, 1.52),
    (0.0, 0.08, None),  # 9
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
lens = build(ROWS, distance=DISTANCE)
out["bf"] = focus(lens)
print(json.dumps(out))
