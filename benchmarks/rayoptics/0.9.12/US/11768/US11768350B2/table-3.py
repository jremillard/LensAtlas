"""Miniature camera lens, 4 elements, 9.7 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.49  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    4: (-0.128, 0.00123, -0.000908, 0.00218, -0.00325, 0.00222, -0.000745, 8.07e-05, 1.56e-05, -3.62e-06),
    5: (30.7, 0.0136, -0.00322, -0.0069, 0.0188, -0.0185, 0.0128, -0.00617, 0.00161, -0.000164),
    6: (-16.9, -0.0432, 0.0245, -0.00247, 0.00025, 0.000528, -0.0004, -0.000143, -3.27e-05, 3.78e-05),
    7: (0.0833, -0.0854, 0.0541, -0.00848, 0.00501, -0.000814, 0.00282, -0.00657, 0.00279, 9.37e-14),
    8: (39.7, 0.00103, -0.00808, 0.0264, -0.0154, 0.00328, 0.0, 0.0, 0.0, 0.0),
    9: (91.0, 0.0199, -0.00222, -0.00272, 0.0212, -0.00948, -0.00856, 0.00659, 2.77e-15, 1.25e-15),
    10: (0.509, -0.0165, -0.00641, 0.00832, 0.00336, -0.00513, 0.00176, 0.000333, 0.0, 0.0),
    11: (2.71, -0.0305, -0.00701, 0.0162, -0.0214, 0.0158, -0.00442, 2.49e-12, -2.1e-15, 1.92e-15),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 1.618, 1.6349),  # 1
    (0.0, 1.618, 1.6349),
    (0.0, 1.1326, None),
    (2.5334, 1.6158, 1.535),
    (-9.5126, 0.0488, None),  # 5
    (-93.4595, 0.6275, 1.615),
    (1.8544, 0.4367, None),
    (8.4131, 0.95, 1.6714),
    (-27.9766, 0.15, None),
    (4.0165, 0.95, 1.615),  # 10
    (3.5824, 3.483, None),
    (0.0, 0.2427, 1.5441),
    (0.0, 1.07, None),  # 13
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
