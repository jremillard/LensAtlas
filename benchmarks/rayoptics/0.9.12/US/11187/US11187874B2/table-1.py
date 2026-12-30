"""Camera lens, 9 elements, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 0.058  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    5: (-9.35, -0.00177, -0.000138, -1.23e-06, 2.82e-06, -1.58e-07, 0.0, 0.0),
    6: (-0.75, -0.000694, 0.00021, -4.81e-05, -3.26e-06, 4.96e-06, 0.0, 0.0),
    11: (1.28, -0.00151, -0.00025, 0.000295, 1.58e-05, -2.3e-06, 0.0, 0.0),
    12: (-2.44, 0.00747, -0.000788, 0.000767, -1.39e-05, -7.49e-07, 0.0, 0.0),
    16: (-0.24, 0.0016, -5.83e-05, -4.59e-05, -2.54e-06, 1.54e-06, -8.29e-07, 8.6e-08),
    17: (4.86, 0.00997, -0.000563, 1.1e-05, 4.2e-06, -7.21e-06, 7.84e-07, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (18.3, 2.2, 1.8),  # 1
    (6.88, 3.07, None),
    (8.75, 0.95, 1.8),
    (3.79, 2.0, None),
    (6.47, 0.5, 1.75),  # 5
    (1.836, 1.68, None),
    (-51.09, 0.5, 1.8),
    (10.1, 4.4, 1.85),
    (-7.02, 1.73, None),
    (0.0, -0.2, None),  # 10
    (3.72, 1.21, 1.61),
    (-5.31, 0.41, None),
    (-16.36, 0.5, 1.85),
    (2.47, 1.79, 1.6),
    (0.0, 1.57, None),  # 15
    (5.67, 1.4, 1.61),
    (-8.72, 0.5, None),
    (0.0, 0.7, 1.52),
    (0.0, 0.591, None),  # 19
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
out["bf"] = focus(lens)
out["f"] = focal_length(lens)
print(json.dumps(out))
