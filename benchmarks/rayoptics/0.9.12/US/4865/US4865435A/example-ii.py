"""Camera lens, 2 elements, 12 mm, f/1.38. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.6  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-0.435, -1.177e-05, 5.857e-06, -3.521e-07, 8.086e-09),
    3: (0.0, -0.003535, -0.002682, 0.0001874, 1.394e-11),
    4: (0.0, -0.01411, -0.002221, -5.625e-09, -3.768e-11),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (5.5, 3.5, 1.48554),  # 1
    (35.043, 6.074, None),
    (3.752, 1.5, 1.48554),
    (2.75, 2.1, None),
    (0.0, 0.54, 1.52),  # 5
    (0.0, 0.0, None),  # 6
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
