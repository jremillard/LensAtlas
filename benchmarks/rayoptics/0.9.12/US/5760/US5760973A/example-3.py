"""Camera lens, 7 elements, 28.8 mm, f/2.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (0.7178, -6.3549e-05, 2.4889e-06, -8.9139e-08, 1.0759e-09),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-22.144, 1.01, 1.56019),  # 1
    (71.703, 0.1, None),
    (13.622, 3.1, 1.78195),
    (-13.524, 1.2, 1.84666),
    (-39.852, 1.06, None),  # 5
    (0.0, 2.12, None),
    (-11.682, 0.8, 1.48749),
    (25.478, 4.8, 1.834),
    (-7.529, 0.8, 1.74616),
    (-21.181, 2.51, None),  # 10
    (-10.086, 1.0, 1.65182),
    (-18.682, 18.047876, None),  # 12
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
