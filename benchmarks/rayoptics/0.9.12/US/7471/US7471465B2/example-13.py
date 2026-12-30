"""Small fisheye lens, 6 elements, 0.8 mm, f/2.85. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.04  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 7.05e-07, 7.816e-08, 3.559e-09, -1.64e-12),
    4: (-0.7555, 0.001292, 4.341e-05, 7.132e-06, -9.406e-07),
    5: (0.0, -9.344e-06, -1.547e-06, -9.425e-08, -2.194e-08),
    6: (-1.4233, -0.002058, 0.0005929, 3.718e-05, -2.401e-06),
    11: (1.4511, -0.07684, 0.03978, -0.04413, 0.0),
    12: (-0.7698, 0.03193, 0.003816, -0.001947, 0.00228),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (23.029, 1.2, 1.6968),  # 1
    (10.081, 4.906, None),
    (86.782, 0.95, 1.5251),
    (4.296, 2.724, None),
    (-11.332, 0.85, 1.5251),  # 5
    (1.983, 0.727, None),
    (4.036, 4.177, 1.8467),
    (-27.917, 1.652, None),
    (0.0, 0.7, 1.8467),
    (4.556, 0.1, None),  # 10
    (1.891, 2.983, 1.5917),
    (-1.669, 0.815, None),
    (0.0, 0.5, 1.5163),
    (0.0, 1.03, None),  # 14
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
