"""Very wide-angle projection lens, 11 lenses, f = 8.8 mm, F/3, half field 55 degrees. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 550.0  # nm
STOP = 8
EPD = 0.44  # no value depends on it
DISTANCE = 755.0  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (-0.8938386, 1.99e-05, -7.468e-08, 3.523e-10, -5.97e-13),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (69.7004, 3.0, 1.62261),  # 1
    (25.176, 0.05, None),
    (25.176, 4.0, 1.49296),
    (11.09472, 35.68789, None),
    (74.447, 1.866667, 1.77582),  # 5
    (9.0968, 7.2, 1.62366),
    (-12.5675, 2.0, 1.77582),
    (-46.676, 6.775973, None),
    (-80.8308, 2.333333, 1.71583),
    (85.79379, 1.491645, None),  # 10
    (-67.755, 5.352434, 1.4983),
    (-18.0787, 0.1866667, None),
    (56.217, 9.481976, 1.4983),
    (-27.3991, 0.1866667, None),
    (91.167, 2.4, 1.81185),  # 15
    (20.5695, 11.47223, 1.4983),
    (-115.465, 0.1866667, None),
    (32.0, 5.992456, 1.4983),
    (231.217, 2.692432, None),
    (0.0, 23.4, 1.51852),  # 20
    (0.0, 1.0, None),
    (0.0, 3.0, 1.48897),
    (0.0, 0.48, None),  # 23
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


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["magnification"] = magnification(lens)
lens = build(ROWS)
out["bfl"] = focus(lens)
print(json.dumps(out))
