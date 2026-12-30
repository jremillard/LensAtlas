"""Wide-angle lens, 6 elements, 3.623 mm, f/2.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.18  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    5: (0.0, 0.000579212, 0.000475295, 4.5e-05, 9.38e-06, -7.29e-18, -5.76e-20, -4.55e-22),
    6: (0.0, 0.004035, 0.000509, 2e-05, 1.67e-05, -7.31e-18, -5.77e-20, -4.55e-22),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (65.994, 0.8, 1.770652),  # 1
    (4.0, 3.539, None),
    (5.626, 2.716, 1.772499),
    (3.878, 0.781, None),
    (30.784, 1.825, 1.509908),  # 5
    (-5.515, 0.1, None),
    (0.0, 0.915, None),
    (-11.008, 2.598, 1.496928),
    (-3.68, 3.086, None),
    (10.274, 0.8, 1.899603),  # 10
    (4.61, 3.075, 1.748955),
    (237.648, 4.266, None),  # 12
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


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
