"""Tiny wafer lens for endoscopes, 0.451 mm f/3.3, field 110 degrees, example 1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 0.023  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (-0.6821, 2.9977, -322.1547, 7864.9826, -96105.453, 434407.37, 0.0),
    4: (-0.575, 0.428, -183.8806, 9016.2761, -193405.0, 1443867.6, 0.0),
    8: (-1.0648, -2.8303, 554.7405, -32309.038, 878282.32, -11133684.0, 53006285.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.3, 1.517),  # 1
    (0.0, 0.02, 1.511),
    (0.235, 0.1814, None),
    (0.374, 0.0928, 1.59),
    (0.0, 0.25, 1.517),  # 5
    (0.0, 0.255, 1.517),
    (0.0, 0.1008, 1.511),
    (-0.3227, 0.05, None),
    (0.0, 0.405, 1.517),
    (0.0, 0.4, 1.517),  # 10
    (0.0, 0.045, None),  # 11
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
out["ttl"] = None  # this program cannot calculate it
print(json.dumps(out))
