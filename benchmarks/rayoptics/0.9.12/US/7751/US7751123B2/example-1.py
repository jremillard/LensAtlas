"""Phone camera lens with a ceramic front lens, 3 elements, 3.79 mm, f/2.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.19  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    4: (0.737772, -0.0191167, -0.268967, 0.397731, -0.165926, 0.0),
    5: (-2.6406, -0.220608, 0.133478, -0.0824039, 0.0221891, 0.000363107),
    6: (-165.444, -0.0604354, 0.0315773, -0.00680383, 0.000463038, 2.47792e-05),
    7: (-10.7971, -0.0688965, 0.0177122, -0.0028172, 0.000174517, 3.80665e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (4.34118, 1.0, 1.9147),  # 1
    (14.16802, 0.59739, None),
    (0.0, 0.70797, None),
    (-1.81781, 1.21, 1.53373),
    (-0.98389, 0.099997, None),  # 5
    (4.72134, 0.78, 1.58547),
    (1.67633, 1.865957, None),  # 7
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
