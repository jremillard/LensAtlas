"""Miniature camera lens, 4 elements, 4.9 mm, f/2.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.25  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.35885, -0.0011794, 0.00053463, 0.0),
    2: (5.2264, 0.011141, 0.0010771, 0.0),
    4: (-2.0296, -0.030425, -0.0083232, -0.03768),
    5: (-41.823, 0.047941, -0.0154, 0.0),
    6: (19.967, 0.027582, -0.00017023, 0.0),
    7: (-6.1217, -0.027227, 0.0067906, 0.0),
    8: (-3.5486e+19, 0.0035355, -0.00011022, 0.0),
    9: (-593180000.0, -0.0067287, -0.00076835, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.82, 1.22, 1.5831),  # 1
    (4.06, 0.23, None),
    (0.0, 0.4, None),
    (-2.28, 0.5, 1.5839),
    (-7.13, 0.11, None),  # 5
    (-7.16, 0.87, 1.8061),
    (-2.79, 0.1, None),
    (300.0, 1.5, 1.5091),
    (-247.18, 1.73, None),  # 9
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
