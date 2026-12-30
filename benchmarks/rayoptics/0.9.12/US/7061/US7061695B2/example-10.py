"""Camera lens, 3 elements, 6 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.3  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    3: (19.20642, -0.0070615316, -0.0049871689, -0.0050968902, -0.0015398137, 0.0, 0.0, 0.0),
    6: (0.0, 0.028273501, 0.043970671, -0.13390053, 0.26369506, -0.21986646, 0.061393227, 0.0),
    7: (0.0, 0.044335164, -0.002864521, 0.01571244, -0.0063562225, 0.0009982486, 6.6647972e-06, 0.0),
    10: (0.0, -0.012698182, 0.00078047612, -7.4700454e-05, 2.3005797e-06, 5.1324328e-09, 1.1217011e-09, 9.3302613e-11),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.05, None),  # 1
    (1.88232, 1.312, 1.53),
    (6.47514, 0.173, None),
    (0.0, 0.076, None),
    (0.0, 0.834, None),  # 5
    (-1.26752, 0.79, 1.583),
    (-1.82725, -0.367, None),
    (0.0, 0.463, None),
    (9.20618, 2.022, 1.53),
    (11.13405, 1.453, None),  # 10
    (0.0, 0.3, 1.523),
    (0.0, 0.025, None),  # 12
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
