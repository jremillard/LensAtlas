"""Wide-angle lens, 6 elements, 1.37 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.07  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (0.0, 0.010165, -0.0033934, 0.00021572, 0.0, 0.0, 0.0),
    4: (0.0, 0.030894, 0.0068985, -0.0040957, 0.0, 0.0, 0.0),
    8: (0.0, 0.016471, 0.0014406, -0.00021907, 0.0, 0.0, 0.0),
    9: (0.0, -0.034606, 0.019038, -0.0027559, 0.0, 0.0, 0.0),
    10: (0.0, -0.096853, 0.010546, -0.0036652, 0.0, 0.0, 0.0),
    11: (0.0, -0.086384, 0.014204, -0.0025953, 0.0, 0.0, 0.0),
    12: (0.0, -0.053198, 0.0084119, -0.0021512, 0.00022608, -8.5593e-06, -7.1081e-06),
    13: (0.0, 0.0011557, 0.00053312, 0.00076333, -0.00024666, 5.9705e-05, -7.6087e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (13.868, 0.6, 1.6),  # 1
    (1.998, 1.394, None),
    (11.051, 0.6, 1.54),
    (1.685, 0.82, None),
    (-9.684, 0.749, 1.95),  # 5
    (-4.051, 0.369, None),
    (0.0, 0.603, None),
    (4.754, 1.292, 1.54),
    (-2.336, 0.1, None),
    (-15.535, 0.6, 1.67),  # 10
    (2.044, 0.155, None),
    (2.221, 1.94, 1.54),
    (-2.511, 1.149, None),
    (0.0, 0.3, 1.52),
    (0.0, 0.622, None),  # 15
    (0.0, 0.4, 1.52),
    (0.0, 0.526, None),  # 17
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
