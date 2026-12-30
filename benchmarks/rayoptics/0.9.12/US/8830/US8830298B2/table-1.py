"""Wide-angle lens, 5 elements, 0.95 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.048  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    3: (-1.974281, -0.041192, 0.005065, -0.0002),
    4: (-0.770286, -0.216903, -0.015592, -0.016246),
    5: (0.90886, -0.019677, -0.005351, -0.001061),
    6: (5.364467, 0.125059, -0.164217, 0.240824),
    10: (-0.841657, 0.019348, -0.012266, -0.00025),
    11: (-0.055434, 0.163871, -0.062138, 0.006209),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (9.52, 1.0, 1.835),  # 1
    (3.581, 1.78, None),
    (3.242, 0.85, 1.5327),
    (0.65, 0.82, None),
    (2.291, 1.61, 1.584),  # 5
    (4.625, 0.1, None),
    (0.0, 0.05, None),
    (3.981, 1.18, 1.497),
    (-1.422, 1.1, None),
    (3.159, 1.52, 1.5327),  # 10
    (-4.561, 0.775, None),
    (0.0, 0.4, 1.5163),
    (0.0, 0.1, None),  # 13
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
