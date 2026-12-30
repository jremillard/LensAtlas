"""Wide-angle lens, 3 elements, 0.5 mm, f/5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.025  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-8.15433, -0.733094, 0.783379, 0.0494383, -0.314264),
    2: (-1.36827, 10.1951, 13.6366, -666.103, 3069.23),
    3: (-0.54919, 3.7659, -30.9376, 782.579, -7112.08),
    4: (-1.0, 1.91646, 487.924, -60537.4, 1933940.0),
    6: (-0.00118851, -0.67218, -17.2455, 214.62, -730.63),
    7: (-5.49285, -5.61596, 44.7699, -220.98, 420.899),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.82342, 0.3, 1.544),  # 1
    (0.16475, 0.276, None),
    (0.36356, 0.344, 1.634),
    (2.15911, 0.026, None),
    (0.0, 0.151, None),  # 5
    (1.48952, 0.491, 1.514),
    (-0.42266, 0.2, None),
    (0.0, 0.3, 1.517),
    (0.0, 0.221, None),  # 9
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
