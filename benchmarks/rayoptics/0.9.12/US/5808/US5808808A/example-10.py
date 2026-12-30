"""Camera lens, 5 elements, 20.05 mm, f/3.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, -2.284e-06, 1.2264e-07, -9.0113e-10, 2.8559e-12),
    6: (0.0, 2.7182e-05, -2.0372e-06, 0.0, 0.0),
    8: (0.0, -4.4588e-05, -4.2431e-06, 7.312e-08, -5.1848e-10),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (67.1433, 1.9, 1.497),  # 1
    (15.1994, 32.539, None),
    (11.5686, 4.919, 1.7859),
    (5.6481, 5.171, 1.603),
    (-21.88, 0.609, 1.7552),  # 5
    (-48.7502, 1.0, None),
    (0.0, 15.361, None),
    (-13.4149, 1.5, 1.497),
    (-34.1205, 7.028497, None),  # 9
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
