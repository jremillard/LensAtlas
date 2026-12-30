"""Wide-angle projection lens for reflective liquid crystal panels, screen at 845 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 1.0  # no value depends on it
DISTANCE = 845.0  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (0.0, -1.21996e-06, -7.8862e-09, 4.52734e-12, 2.81555e-15, -1.80179e-17),
    16: (0.0, -2.39194e-06, -5.23377e-10, -5.3322e-13, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (53.65689, 10.0, 1.834387),  # 1
    (28.68577, 9.940042, None),
    (214.83798, 2.8, 1.710031),
    (32.58226, 24.06043, None),
    (76.90179, 6.75111, 1.85),  # 5
    (-147.6845, 0.1, None),
    (0.0, 30.336, 1.5168),
    (0.0, 0.0, None),
    (0.0, 31.638659, None),
    (171.65358, 12.054459, 1.627529),  # 10
    (-39.68992, 1.3528, None),
    (-35.01697, 2.8, 1.764543),
    (-1962.54668, 0.744422, None),
    (108.9945, 14.011345, 1.708361),
    (-62.87504, 2.416859, None),  # 15
    (84.33803, 5.145542, 1.4914),
    (746.3326, 8.959087, None),
    (0.0, 41.225245, 1.5168),
    (0.0, 5.999997, None),  # 19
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["bf"] = focus(lens)
print(json.dumps(out))
