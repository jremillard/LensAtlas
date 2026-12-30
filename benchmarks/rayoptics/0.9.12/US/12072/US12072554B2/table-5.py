"""Camera lens, 7 elements. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.7  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (-0.772, 3.51e-06, 4.83e-08, 0.0, 0.0),
    9: (-3.47, 2.82e-05, -1.04e-08, 0.0, 0.0),
    15: (0.0, 1.33e-05, -4.56e-07, 2.63e-10, -4.37e-12),
    16: (0.0, 1.04e-05, -6.41e-07, 1.66e-10, 2.85e-12),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (24.328, 2.598, 1.773),  # 1
    (15.264, 9.725, None),
    (500.0, 2.5, 1.835),
    (20.273, 21.609, None),
    (49.06, 4.691, 1.804),  # 5
    (-85.802, 10.081, None),
    (0.0, 6.266, None),
    (20.279, 6.546, 1.497),
    (-36.788, 4.915, None),
    (-302.321, 2.5, 1.808),  # 10
    (17.125, 1.521, None),
    (22.18, 6.392, 1.593),
    (-37.145, 11.003, None),
    (-53.514, 3.05, 1.756),
    (-120.0, 0.5, None),  # 15
    (0.0, 1.1, 1.517),
    (0.0, 0.5, None),
    (0.0, 1.1, 1.517),
    (0.0, 3.39, None),  # 19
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
