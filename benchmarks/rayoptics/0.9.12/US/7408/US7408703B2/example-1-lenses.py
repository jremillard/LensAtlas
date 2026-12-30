"""All-round camera, middle picture through lenses. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.037  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (-0.814, -0.001304, -0.003388, 0.0004371, -7.611e-05),
    12: (7.287, -0.01214, 0.0006983, -0.0002812, 1.681e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (22.051, 0.44, 1.84666),  # 1
    (1.522, 1.76, None),
    (3.826, 1.1, 1.5168),
    (-5.316, 3.68, None),
    (0.0, 0.15, None),  # 5
    (-1.292, 1.1, 1.84666),
    (1.867, 1.69, 1.72916),
    (-3.223, 0.11, None),
    (5.759, 1.62, 1.72916),
    (-6.777, 0.11, None),  # 10
    (3.97, 1.62, 1.52404),
    (-11.959, 0.37, None),
    (0.0, 2.0, 1.5168),
    (0.0, 1.0532, None),  # 14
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
