"""Camera lens, 4 elements, 100 mm, f/3.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A5, A6, A7, A8, A9, A10
    3: (-0.138788, -3.7274699999999995e-06, 2.2050999999999998e-07, -1.5356700000000001e-09, -1.1415200000000002e-10, -1.92405e-12, 2.93642e-14, 2.2760200000000003e-15),
    8: (-0.06697020000000001, -1.8045299999999998e-06, 7.57435e-07, -7.699e-08, 8.38416e-10, 1.28009e-10, 2.11799e-12, -3.0951499999999997e-13),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (27.198, 12.85, 1.6968),  # 1
    (51.861, 3.53, None),
    (-165.831, 2.35, 1.567),
    (23.655, 2.43, None),
    (34.088, 8.11, 1.492),  # 5
    (-59.494, 22.72, None),
    (-15.95, 4.71, 1.567),
    (-17.94, 47.699377, None),  # 8
]


def build(table, distance=1e10, first=1):
    """first: number of the first row in the lens."""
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
        if first + i - 1 in ASPHERES:
            conic, *terms = ASPHERES[first + i - 1]
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, 0.0, *terms],  # starts with r^1
            )
    opm.update_model()
    return opm


def focal_length(opm):
    """1 / power, also if the last medium is not air."""
    return float(opm["analysis_results"]["parax_data"].fod.fl_obj)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
radius, thickness, index = ROWS[0]
out["f_element1"] = focal_length(build([(radius, thickness, index), (ROWS[1][0], 0.0, None)], first=1))
radius, thickness, index = ROWS[6]
out["f_element4"] = focal_length(build([(radius, thickness, index), (ROWS[7][0], 0.0, None)], first=7))
print(json.dumps(out))
