"""Wide-angle lens, 4 elements, 16.085 mm, f/2.85. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.8  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 3.4996e-05, -7.074e-08, 3.479e-11, 2.8106e-14),
    2: (0.0, 4.6106e-05, 9.3818e-08, 1.1243e-09, -4.6402e-12),
    6: (0.0, 0.00011463, -3.2515e-07, 1.6769e-08, -3.156e-10),
    8: (0.0, 4.656e-05, 5.6073e-07, -6.1941e-09, 3.1651e-11),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (52.448, 3.559, 1.51728),  # 1
    (12.4791, 28.039, None),
    (0.0, 0.9, None),
    (12.0167, 4.807, 1.84666),
    (6.6074, 6.895, 1.6779),  # 5
    (-71.6695, 11.8, None),
    (-9.5672, 2.0, 1.497),
    (-13.9833, 7.029752, None),  # 8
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
