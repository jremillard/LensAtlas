"""Wide-angle projection lens with a long back distance, 91.52 mm, F/4.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 6
EPD = 1.0  # no value depends on it
DISTANCE = 1885.086  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, 5.0592e-07, 1.6167e-11, -2.8644e-14, 3.622e-17, -1.2681e-20, 1.7418e-24),
    10: (0.0, -1.8003e-06, 5.1642e-10, -2.7362e-12, 6.2083e-16, 3.0851e-18, -3.0618e-21),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (112.8827, 8.0, 1.49354),  # 1
    (47.0795, 80.18, None),
    (-83.8357, 3.0, 1.79014),
    (27.1015, 12.0, 1.79192),
    (-160.8239, 11.78, None),  # 5
    (0.0, 3.9111, None),
    (376.5779, 13.0, 1.51872),
    (-29.542, 3.0, 1.81264),
    (-282.5645, 9.9778, None),
    (-80.4535, 9.0, 1.49354),  # 10
    (-54.6521, 1.0, None),
    (-360.6606, 17.0, 1.51872),
    (-46.7772, 235.65, None),
    (0.0, 2.5, 1.52458),
    (0.0, 0.7475847, None),  # 15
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
