"""Camera lens, 7 elements. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.23  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, -0.016, 0.007, -0.063, 0.073, -0.063, 0.012),
    2: (0.0, -0.141, 0.245, -0.369, 0.286, -0.125, 0.018),
    3: (0.0, -0.255, 0.526, -0.643, 0.474, -0.171, 0.021),
    4: (-10.034, -0.12, 0.324, -0.354, 0.22, -0.048, 0.0),
    5: (0.0, -0.103, 0.006, -0.028, 0.022, -0.02, 0.015),
    6: (0.0, -0.068, -0.026, 0.011, -0.018, 0.023, -0.009),
    7: (-2.42, -0.021, 0.032, -0.016, 0.011, 0.001, -0.001),
    8: (-0.992, -0.018, 0.029, -0.011, -0.001, 0.002, 0.0),
    9: (0.398, 0.067, 0.007, -0.002, 0.001, -0.001, 0.0),
    10: (-0.449, 0.041, 0.024, 0.005, -0.005, 0.0, 0.0),
    11: (0.0, -0.103, 0.004, 0.016, -0.011, 0.002, 0.0),
    12: (0.0, -0.118, 0.028, -0.003, 0.0, 0.0, 0.0),
    13: (-21.513, -0.141, 0.025, 0.004, -0.001, 0.0, 0.0),
    14: (-6.544, -0.087, 0.026, -0.005, 0.0, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.004, 0.44, 1.544),  # 1
    (9.413, 0.102, None),
    (5.035, 0.22, 1.635),
    (2.52, 0.305, None),
    (4.272, 0.481, 1.544),  # 5
    (-18.245, 0.322, None),
    (-2.964, 0.262, 1.635),
    (-2.883, 0.125, None),
    (-2.348, 0.329, 1.544),
    (-1.975, 0.15, None),  # 10
    (5.085, 0.581, 1.635),
    (2.965, 0.516, None),
    (2.794, 0.5, 1.544),
    (1.494, 0.317, None),
    (0.0, 0.3, 1.517),  # 15
    (0.0, 0.503, None),  # 16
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
