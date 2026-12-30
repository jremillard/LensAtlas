"""Wide-angle wafer lens, 1.63 mm f/3.2, 91 degrees, example 2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.082  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (-1.2092, -0.0276, -0.0135, 0.0158, -0.0046, -0.0002),
    4: (-0.1514, -0.0954, 0.1893, -0.9376, 3.04, 0.0),
    9: (0.9264, 0.7763, -4.2115, 60.7413, -227.4082, 0.0),
    10: (-18.9239, 0.0329, -0.204, -0.002, 0.0572, 0.0038),
    14: (190.8021, 0.1543, -0.2532, 0.0857, -0.013, -0.0035),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.3, 1.517),  # 1
    (0.0, 0.02, 1.511),
    (1.694, 1.157, None),
    (0.659, 0.256, 1.52),
    (0.0, 0.0, None),  # 5
    (0.0, 0.3, 1.517),
    (0.0, 0.0, None),
    (0.0, 0.147, 1.595),
    (1.83, 0.58, None),
    (2.033, 0.095, 1.511),  # 10
    (0.0, 0.0, None),
    (0.0, 0.3, 1.517),
    (0.0, 0.191, 1.511),
    (19.254, 0.541, None),
    (0.0, 0.4, 1.517),  # 15
    (0.0, 0.04, None),  # 16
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
