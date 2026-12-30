"""Dot projector lens, 3 lenses, 4.4716 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 940.0  # nm
STOP = 6  # not given in the patent
EPD = 0.22  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-3.8536, 0.8827, -1.3483, -1.6544, 28.235, -95.399, 148.56, -94.57),
    2: (28.006, -0.037555, 0.75176, -12.964, 82.863, -261.82, 387.43, -228.31),
    3: (-15.916, -5.4554, 33.977, 47.973, -9924.0, 169340.0, -1252700.0, 3466200.0),
    4: (4.8551, -0.14772, 5.9549, -14.205, -988.1, 17467.0, -113480.0, 258270.0),
    5: (-15.456, -0.049533, 0.077808, -0.45691, 3.7734, -10.37, 14.689, -8.0578),
    6: (-0.28443, -0.00522, -0.17555, 1.3544, -5.7844, 13.717, -16.713, 8.6155),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.840424, 0.566, 1.6337),  # 1
    (3.753803, 0.749, None),
    (-0.76958, 0.245, 1.7399),
    (1.597125, 0.67, None),
    (-3.43374, 0.57, 1.7399),  # 5
    (-0.96333, 399.64, None),  # 6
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
