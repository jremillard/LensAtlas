"""Miniature camera lens, 4 elements, 4.7 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.24  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (4.4464, -0.015236, 0.029696, -0.018646, 0.011479),
    5: (-72.6121, 0.059393, -0.045685, 0.0063494, 0.0),
    6: (0.0, 0.081807, -0.03284, 0.003236, 0.0),
    7: (0.0351, -0.031521, 0.034947, -0.0058668, 0.00081743),
    8: (-5.1533, -0.042264, -0.00068941, 0.0020097, -0.00018108),
    9: (-1.512, -0.087478, 0.016023, -0.001889, 0.00010554),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.15, None),  # 1
    (3.0692, 0.8643, 1.60311),
    (-9.7138, 0.4067, None),
    (-3.1668, 0.6274, 1.57268),
    (4.6548, 0.2073, None),  # 5
    (155.1654, 1.0145, 1.50913),
    (-2.6924, 0.2, None),
    (1.7906, 0.9873, 1.50913),
    (1.651, 1.6285, None),
    (0.0, 0.5, 1.51633),  # 10
    (0.0, 0.2357, None),  # 11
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
