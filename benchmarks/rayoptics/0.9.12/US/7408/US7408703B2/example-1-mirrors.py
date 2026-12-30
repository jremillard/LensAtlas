"""All-round camera, ring picture over two mirrors. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.577, 2.8e-05, 0.0, 0.0, 0.0),
    2: (-0.478, -3e-06, 0.0, 0.0, 0.0),
    9: (-0.814, -0.001304, -0.003388, 0.0004371, -7.611e-05),
    10: (7.287, -0.01214, 0.0006983, -0.0002812, 1.681e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (12.687, -3.68, "mirror"),  # 1
    (24.582, 3.68, "mirror"),
    (0.0, 0.15, None),
    (-1.292, 1.1, 1.84666),
    (1.867, 1.69, 1.72916),  # 5
    (-3.223, 0.11, None),
    (5.759, 1.62, 1.72916),
    (-6.777, 0.11, None),
    (3.97, 1.62, 1.52404),
    (-11.959, 0.37, None),  # 10
    (0.0, 2.0, 1.5168),
    (0.0, 1.0336, None),  # 12
]


def build(table, distance=1e10, front=1.0, first=1):
    """first: number of the first row in the lens."""
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
    sm.gaps[0].medium = ConstantIndex(front, "front")
    for i, (radius, thickness, index) in enumerate(table, start=1):
        glass = ["REFL"] if index == "mirror" else [index] if index else []
        sm.add_surface([radius, thickness, *glass])
        if i == min(STOP, len(table)):
            sm.set_stop()
        if first + i - 1 in ASPHERES:
            conic, *terms = ASPHERES[first + i - 1]
            sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, *terms],  # starts with r^2
            )
    opm.update_model()
    return opm


def focal_length(opm):
    """1 / power, also if the media in front and behind are not air."""
    return 1 / float(opm["analysis_results"]["parax_data"].fod.power)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
out["f12"] = abs(focal_length(build(ROWS[0:2], first=1)))
print(json.dumps(out))
