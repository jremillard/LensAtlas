"""Camera lens, 5 elements. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 0.13  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-0.3013, 0.02864, 0.7652, -5.27, 27.36, -82.98, 113.8),
    4: (12.26, 0.05674, 0.5807, -9.555, -7.038, 323.4, -1045.0),
    5: (8.347, 0.3443, -1.202, 0.2433, -0.489, 0.0, 0.0),
    9: (-41.69, 0.0885, -0.8152, 1.359, -0.9521, 0.3136, -0.04176),
    12: (-34.29, 0.007345, -0.1608, 0.08299, -0.01406, -0.006955, 0.003822),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.874, 0.232, 1.52),  # 1
    (0.0, 0.4, 1.474),
    (0.0, 0.05, 1.55),
    (1.846, 0.279, None),
    (-4.004, 0.05, 1.52),  # 5
    (0.0, 0.4, 1.474),
    (0.0, 0.0, None),
    (0.0, 0.05, None),
    (1.72, 0.16, 1.52),
    (0.0, 0.4, 1.474),  # 10
    (0.0, 0.196, 1.55),
    (2.093, 0.432, None),
    (0.0, 0.4, 1.516),
    (0.0, 0.076, None),  # 14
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
