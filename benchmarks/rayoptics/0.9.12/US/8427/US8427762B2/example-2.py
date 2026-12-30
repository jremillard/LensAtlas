"""Camera lens, 9 elements, 85 mm, f/1.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    16: (0.0, -8.12983e-07, -1.01491e-09, 2.41503e-12, -2.18565e-15),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (185.977, 2.36, 1.84666),  # 1
    (1560.254, 0.2, None),
    (47.954, 7.17, 1.56907),
    (1255.15, 0.15, None),
    (32.139, 7.6, 1.56907),  # 5
    (226.918, 0.15, None),
    (369.606, 1.88, 1.71736),
    (27.048, 8.52, None),
    (0.0, 3.82, None),
    (-72.482, 2.06, 1.84666),  # 10
    (-38.716, 1.34, 1.53172),
    (37.918, 16.56, None),
    (-226.944, 1.64, 1.71736),
    (34.288, 11.2, 1.804),
    (-820.164, 0.49, None),  # 15
    (70.556, 5.53, 1.83481),
    (-118.727, 42.34, None),  # 17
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
out["bf"] = focus(lens)
print(json.dumps(out))
