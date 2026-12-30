"""Small projection lens for display glasses, 9 mm, embodiment 2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.46  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-0.253, 0.00174, -0.00014, 0.000236, -0.00025, 0.000139, -4.41e-05, 8.08e-06, -7.9e-07, 3.19e-08),
    2: (0.0, 0.00664, -0.0026, 0.000667, 7.19e-05, -0.00013, 4.61e-05, -8.13e-06, 7.22e-07, -2.54e-08),
    3: (-5.554, 0.00569, -0.00012, -0.00382, 0.00372, -0.00188, 0.000567, -0.000102, 1.02e-05, -4.25e-07),
    4: (-1.21, -0.0123, 0.00795, -0.00782, 0.00693, -0.00382, 0.0013, -0.000263, 2.89e-05, -1.35e-06),
    9: (-0.768, 0.0129, 0.00344, -0.00121, 0.000419, -0.00015, 3.75e-05, -5.45e-06, 4.3e-07, -1.43e-08),
    10: (-0.868, 0.00529, 0.0013, -0.00027, 5.92e-05, -1.54e-05, 2.55e-06, -2.39e-07, 1.2e-08, -2.5e-10),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (3.484, 1.549, 1.553),  # 1
    (-24.383, 0.05, None),
    (3.131, 0.51, 1.856),
    (2.05, 1.193, None),
    (-10.419, 0.3, 1.705),  # 5
    (10.324, 0.187, None),
    (21.506, 0.993, 1.883),
    (-6.269, 1.431, None),
    (-1.735, 0.947, 1.896),
    (-2.631, 0.05, None),  # 10
    (9.154, 2.353, 1.742),
    (-37.372, 1.125, None),
    (0.0, 0.11, 1.517),
    (0.0, 1.209, None),  # 14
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
out["image"] = focus(lens)
print(json.dumps(out))
