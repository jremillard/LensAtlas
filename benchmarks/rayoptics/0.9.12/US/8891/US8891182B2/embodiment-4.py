"""Camera lens, 5 elements, 5.086 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.26  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    9: (0.0, -0.00094083, 4.6752e-06, -6.2921e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (25.4431, 1.045, 1.620409),  # 1
    (4.3436, 5.1573, None),
    (-19.0046, 3.0, 1.870422),
    (-7.7741, 1.7743, None),
    (0.0, 2.0, None),  # 5
    (5.9023, 3.0, 1.785897),
    (-5.303, 1.0209, 1.846663),
    (5.3373, 2.7886, None),
    (15.4371, 1.6291, 1.8061),
    (-9.0678, 2.5587, None),  # 10
    (0.0, 2.69, 1.516798),
    (0.0, 0.6803, None),  # 12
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
