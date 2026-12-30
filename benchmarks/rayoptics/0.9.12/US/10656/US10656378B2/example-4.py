"""Wide-angle lens, 5 elements, 0.96 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.048  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (0.0, 0.1252826, -0.08834606, 0.02562461, -0.003969624, 0.0003241312, -1.096162e-05),
    4: (-0.07111143, 0.2558687, -0.097454, -0.01744333, 0.01055979, -0.001256678, 0.0),
    5: (-4.700081e-08, 0.1027121, -0.03097525, 0.03441519, -0.01833207, 0.002908028, 0.0),
    6: (0.0, 0.0551962, 0.02061782, -0.01329832, 0.008279252, 0.0, 0.0),
    10: (22.5, -0.07584138, -0.08866601, 0.05822607, -0.04587047, 0.0, 0.0),
    11: (0.0, -0.03674875, -0.04982746, 0.02066963, -0.005845123, 0.0007998377, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (11.0909, 1.0, 1.744),  # 1
    (2.904, 2.7962, None),
    (28.0, 0.5, 1.535),
    (1.8, 0.6288, None),
    (7.6889, 1.9698, 1.661),  # 5
    (-130.3722, 1.0471, None),
    (0.0, 0.286, None),
    (2.167, 1.9165, 1.55),
    (-1.8443, 0.05, None),
    (10.392, 0.5857, 1.661),  # 10
    (6.4423, 0.3301, None),
    (0.0, 0.61, 1.517),
    (0.0, 1.251, None),  # 13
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
