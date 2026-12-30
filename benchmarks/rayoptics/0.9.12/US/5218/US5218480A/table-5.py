"""Wide-angle projection lens with a long back distance, 41.06 mm, F/2.87. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 13
EPD = 1.0  # no value depends on it
DISTANCE = 821.7067  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, 8.1353e-07, 2.6733e-11, -1.2926e-13, 8.0374e-17, -2.1787e-20, 2.8735e-24),
    4: (0.0, -1.4186e-06, -2.4254e-09, 2.0304e-12, -2.0978e-15, 2.7671e-18, -1.1348e-21),
    5: (0.0, -2.2382e-06, -2.6539e-09, 3.4725e-12, -2.8534e-16, -8.611e-19, 2.0518e-22),
    20: (0.0, 1.6311e-06, 7.6203e-10, 5.8142e-13, 1.2553e-16, -2.0767e-19, 4.5314e-23),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (166.7893, 7.0, 1.49354),  # 1
    (53.7244, 29.0554, None),
    (-2413.095, 6.0, 1.49354),
    (77.5337, 12.1062, None),
    (-439.4338, 5.0, 1.49354),  # 5
    (-470.1938, 47.7318, None),
    (-119.3178, 2.0, 1.7469),
    (21.755, 14.5, 1.81264),
    (-151.4782, 1.0, None),
    (128.5317, 11.0, 1.57829),  # 10
    (-26.9117, 2.0, 1.8393),
    (49.716, 21.45, None),
    (0.0, -20.9413, None),
    (43.9925, 16.1897, 1.51978),
    (-24.1324, 2.0, 1.81264),  # 15
    (214.6256, 2.6536, None),
    (149.7545, 18.5051, 1.51872),
    (-44.8523, 0.2, None),
    (-63.4312, 5.0, 1.49354),
    (-57.8218, 0.2, None),  # 20
    (-571.4227, 22.1721, 1.51872),
    (-48.3718, 170.0, None),
    (0.0, 3.5, 1.51872),
    (0.0, 0.001, None),  # 24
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
