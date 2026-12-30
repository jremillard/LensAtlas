"""Wide projection lens for a liquid crystal television, 19.8 mm, F/1.38, table 8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 545.0  # nm
STOP = 14  # not given in the patent
EPD = 0.99  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (13.073359, 8.4122912e-06, -3.729042e-09, 1.557032e-12, -2.5313516e-16),
    2: (1.8908005, 7.5619955e-06, -1.5145989e-09, -1.8010532e-12, 3.832714e-16),
    18: (-342.69482, -1.572138e-05, 1.3305602e-08, 5.9943478e-14, -2.8583089e-15),
    19: (0.01684093, 1.0722081e-05, 3.6147234e-09, -5.1139067e-12, 4.6122672e-15),
    20: (-25.722656, 2.9601753e-05, -4.8327767e-08, 5.6930335e-11, -4.6567872e-14),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (154.96, 4.55, 1.49345),  # 1
    (70.0, 10.5, None),
    (68.79, 3.0, 1.51877),
    (25.0, 22.6, None),
    (28.982, 3.0, 1.51877),  # 5
    (20.961, 15.302, None),
    (-62.128, 3.0, 1.51877),
    (320.69, 1.9, None),
    (43.112, 6.2, 1.8553),
    (-135.0, 6.074, None),  # 10
    (-350.0, 5.4, 1.83945),
    (-50.732, 6.4161, None),
    (-27.5, 3.0, 1.8553),
    (31.0, 17.0, 1.69988),
    (-40.57, 4.8381, None),  # 15
    (43.851, 17.5, 1.62293),
    (-175.0, 6.9398, None),
    (420.82, 8.7, 1.49345),
    (-39.0, 9.0698, None),
    (-49.0, 3.3, 1.49345),  # 20
    (210.0, 0.0, 1.44712),
    (0.0, 12.6, 1.44712),
    (0.0, 1.1, 1.53994),  # 23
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
