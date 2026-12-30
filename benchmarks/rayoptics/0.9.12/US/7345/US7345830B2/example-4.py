"""Camera lens, 4 elements, 1 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    1: (1.484, -0.3093, 0.8787, -34.78, -113.0, 612.1, 770.3, 7262.0, -100400.0),
    2: (51.68, -0.2114, -1.004, -13.13, -37.05, 49.79, -377.7, -8922.0, 14730.0),
    3: (1.829, -0.8854, -2.39, 50.35, -342.3, -904.9, 6825.0, 41810.0, -255300.0),
    4: (-3.406, -3.168, -9.61, 77.15, 19.71, -405.7, -505.0, 1190.0, -2118.0),
    5: (-49.93, -2.926, 8.618, 4.731, -28.25, -129.8, 104.2, 1190.0, -2118.0),
    6: (-12.82, -0.2621, -1.406, -2.61, 2.505, -6.349, 8.808, 82.64, -196.8),
    7: (-13.65, 1.122, -10.51, -1.643, 13.6, 46.91, -24.25, -33.12, -299.7),
    8: (-5.883, 0.05713, -6.687, 13.47, -12.18, -14.88, 33.26, 27.24, -56.23),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.3689, 0.24012, 1.472819),  # 1
    (17.3941, 0.15241, None),
    (-0.4706, 0.12772, 1.609211),
    (-1.2983, 0.01948, None),
    (0.7869, 0.14115, 1.512221),  # 5
    (0.9131, 0.03576, None),
    (0.3385, 0.16252, 1.512221),
    (0.2711, 0.13636, None),
    (0.0, 0.05844, 1.518249),
    (0.0, 0.08026, None),  # 10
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, *terms],  # starts with r^1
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
