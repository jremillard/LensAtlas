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

ASPHERES = {  # surface: K, A4, A6
    1: (0.271, 1.9e-05, 1.037e-07),
    2: (-0.515, -2e-06, -4.713e-09),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (12.659, -13.82, "mirror"),  # 1
    (28.527, 13.82, "mirror"),
    (0.0, 0.38, None),
    (-2.662, 2.87, 1.84665),
    (3.76, 1.52, 1.72916),  # 5
    (-4.125, 0.08, None),
    (5.822, 0.94, 1.72916),
    (737.67, 0.08, None),
    (3.017, 1.13, 1.72916),
    (6.441, 0.38, None),  # 10
    (0.0, 2.0, 1.5168),
    (0.0, 1.1119, None),  # 12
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
