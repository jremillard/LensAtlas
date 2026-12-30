"""Near-infrared lens, 4 elements, 2.5 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.12  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    2: (0.0, -0.0716, 0.219, -1.5, 3.83, -5.47, 2.28, 0.0),
    3: (0.0, -0.19, -0.484, 0.37, -0.233, 0.0, 0.0, 0.0),
    4: (0.0, -0.315, -0.114, -1.78, 4.07, -1.95, 0.0, 0.0),
    5: (0.0, -0.0693, 0.0766, -1.05, 2.2, -2.1, 0.874, 0.0),
    6: (0.0, 0.27, -0.0799, 0.474, -1.33, 1.86, -0.759, 0.0),
    7: (-0.898, 0.534, -1.27, 2.83, -4.12, 3.55, -1.2, 0.0),
    8: (0.0, -0.244, 0.0975, -0.0258, -0.00357, 0.00444, -0.000867, 0.0),
    9: (-5.22, -0.109, 0.0743, -0.0512, 0.0254, -0.00835, 0.00156, -0.000124),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.091, None),  # 1
    (1.607, 0.55, 1.534),
    (30.068, 0.186, None),
    (-12.787, 0.3, 1.612),
    (-33.168, 0.345, None),  # 5
    (-1.002, 0.453, 1.612),
    (-0.658, 0.08, None),
    (1.844, 0.462, 1.534),
    (0.72, 0.501, None),
    (0.0, 0.5, 1.5085),  # 10
    (0.0, 0.298, None),  # 11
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
