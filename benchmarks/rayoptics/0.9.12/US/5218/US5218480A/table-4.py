"""Wide-angle projection lens with a long back distance, 89.97 mm, F/4.37. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 8
EPD = 1.0  # no value depends on it
DISTANCE = 2916.327  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    12: (0.0, -1.1683e-06, -3.4876e-10, -6.8143e-14, -6.8563e-16, 6.2876e-19, -3.3575e-22),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (232.5495, 15.0, 1.48951),  # 1
    (-2439.08, 0.0, None),
    (146.7255, 5.5, 1.71615),
    (61.2762, 80.1134, None),
    (118.8177, 3.0, 1.71615),  # 5
    (28.3211, 15.0, 1.72733),
    (56.1212, 45.12, None),
    (0.0, 14.9999, None),
    (-449.4696, 12.0, 1.51872),
    (-37.7949, 3.0, 1.81264),  # 10
    (-80.3022, 13.3733, None),
    (-64.1311, 10.0, 1.49354),
    (-71.9387, 1.0, None),
    (-250.9194, 12.0, 1.51872),
    (-51.3697, 231.5135, None),  # 15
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


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["magnification"] = magnification(lens)
print(json.dumps(out))
