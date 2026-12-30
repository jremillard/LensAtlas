"""Wide-angle camera lens without ghost images, f/2.3, example 9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.072  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 0.01339, -0.001621, 8.889e-05, -1.978e-06),
    4: (0.0, 0.01561, 0.004859, -0.001403, 0.0),
    11: (-48.118, 0.0, -0.0004941, 0.0, 0.0),
    12: (0.0, -0.001826, 0.001318, -0.000137, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (13.28, 1.0, 1.72),  # 1
    (3.52, 2.54, None),
    (-9.89, 1.0, 1.53),
    (2.2, 2.89, None),
    (6.44, 1.75, 1.7),  # 5
    (-5.37, 0.1, None),
    (0.0, 1.38, None),
    (7.05, 2.25, 1.73),
    (-2.44, 0.5, 1.92),
    (0.0, 0.1, None),  # 10
    (7.4, 1.86, 1.53),
    (-4.54, 2.0, None),
    (0.0, 0.4, 1.52),
    (0.0, 0.125, None),  # 14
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
out["f"] = focal_length(lens)
out["bf"] = focus(lens)
print(json.dumps(out))
