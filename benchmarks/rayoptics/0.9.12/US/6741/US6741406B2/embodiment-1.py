"""Optical disc lens, 2 elements, 1.7644 mm, f/0.588. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.088  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-0.547154, 0.00352965, -2.97628e-05, 0.000817575, -0.000672788, 0.000182666, -2.57842e-05, -3.68467e-06),
    2: (53.376623, 0.0135569, -0.00981308, -0.000864608, 0.000911478, 0.000366842, -0.000261076, -3.65166e-05),
    3: (0.166987, -0.014044, -0.0241664, 0.00904842, -0.0312037, 0.0417409, -0.0136725, -0.00756099),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.67214, 1.8, 1.6056),  # 1
    (13.5296, 0.096, None),
    (1.45892, 1.278616, 1.6056),
    (0.0, 0.13, None),
    (0.0, 0.1, 1.5302),  # 5
    (0.0, -0.004021955, None),  # 6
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
