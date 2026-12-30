"""Camera lens, 6 elements, 4.08 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.2  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 0.00116007, -9.16717e-05, 7.47802e-06, -2.24845e-07),
    6: (0.0, -0.00109486, -0.000156204, -6.53646e-06, 0.0),
    8: (0.0, 0.00725776, -0.000541265, 0.000491543, -9.86432e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-17.308, 1.2, 1.497),  # 1
    (3.551, 6.0, None),
    (4.309, 2.2, 1.48749),
    (57.767, 0.5, None),
    (0.0, 0.5, None),  # 5
    (3.909, 2.8, 1.497),
    (-3.3, 1.0, 1.583),
    (104.311, 1.0, None),
    (0.0, 1.0, 1.51633),
    (0.0, 0.01, None),  # 10
    (0.0, 0.8, 1.51633),
    (0.0, 2.79, None),  # 12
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
