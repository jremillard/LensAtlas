"""Wide-angle lens, 4 elements, 3.43 mm, f/2.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 850.0  # nm
STOP = 5
EPD = 0.17  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, -0.03292, -0.006212, 0.0006366, -0.0002551),
    4: (-37.85, -0.04559, 0.001281, 0.0005121, -0.0001314),
    6: (0.0, -0.008737, -0.0008015, 0.0004828, -0.0001575),
    7: (-0.5635, 0.01666, 0.005997, -0.002079, 0.0002052),
    8: (0.0, -0.03981, 0.02222, -0.006237, 0.0008093),
    9: (0.0, -0.03398, 0.01484, -0.003135, 0.0003924),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (28.0, 0.389, 1.5348),  # 1
    (1.971, 1.435, None),
    (101.839, 1.048, 1.5348),
    (-7.834, 1.015, None),
    (0.0, 0.991, None),  # 5
    (2.533, 1.75, 1.5348),
    (-2.039, 0.109, None),
    (-4.078, 0.814, 1.6503),
    (6.987, 0.6, None),
    (0.0, 0.21, 1.5168),  # 10
    (0.0, 3.612, None),  # 11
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
