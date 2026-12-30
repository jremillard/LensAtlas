"""Wide-angle lens, 4 elements, 2.35 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 4
EPD = 0.12  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-13.3828, -0.0047049, -0.00099189, 0.00037935, -2.9296e-05, 5.9658e-07),
    2: (-0.7959, -0.0098371, -0.0958, 0.071055, -0.022167, 0.0033587),
    3: (-5.8413, -0.11438, 0.10963, -0.060567, 0.0087072, 0.00019061),
    5: (-5.7076, -0.43935, 0.44651, -0.37485, 0.52554, -0.2775),
    6: (-30.0, -0.10454, -0.012268, 0.0935, -0.049946, 0.0070097),
    7: (-30.0, -0.012401, -0.0055713, 0.0040929, -0.00058743, -1.9745e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (6.361, 0.8, 1.53048),  # 1
    (1.532, 0.801, None),
    (2.807, 0.8, 1.632),
    (0.0, 1.01, 1.53048),
    (-1.347, 0.2, None),  # 5
    (18.036, 0.8, 1.632),
    (7.0, 1.889, None),  # 7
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
out["bf"] = None  # this program cannot calculate it
print(json.dumps(out))
