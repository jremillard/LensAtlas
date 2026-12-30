"""Wide-angle lens, 9 elements, 1.726 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.086  # no value depends on it

ASPHERES = {  # surface: K, A4, A6
    9: (-1.0434, 0.00016161, -1.0469e-05),
    16: (-0.987, -0.0019356, 0.0),
    17: (0.0, 0.00044369, 9.9655e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (18.365, 1.0, 1.816),  # 1
    (7.127, 2.687, None),
    (12.942, 0.9, 1.816),
    (6.256, 1.951, None),
    (20.963, 0.8, 1.8061),  # 5
    (5.569, 2.103, None),
    (-25.048, 0.9, 1.83481),
    (7.323, 3.5, 1.82115),
    (-7.101, 3.056, None),
    (33.957, 1.544, 1.56883),  # 10
    (-6.554, 0.0, None),
    (0.0, 0.812, None),
    (-4.737, 0.7, 1.84666),
    (6.0, 2.147, 1.618),
    (-5.448, 0.1, None),  # 15
    (12.972, 2.8, 1.59201),
    (-4.762, 1.0, None),
    (0.0, 1.8, 1.51633),
    (0.0, 3.0, None),  # 19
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
