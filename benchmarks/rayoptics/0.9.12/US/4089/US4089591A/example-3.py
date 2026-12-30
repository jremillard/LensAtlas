"""Camera lens, 9 elements, 1 mm, f/1.24. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A4
    10: (-1.0, -1.1482231),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (7.76825, 0.07029, 1.61772),  # 1
    (1.0587, 0.606421, None),
    (1.52799, 0.1, 1.78831),
    (6.01587, 0.04, None),
    (6.01587, 0.16462, 1.78831),  # 5
    (-4.1843, 0.002756, None),
    (0.98508, 0.239812, 1.78831),
    (-14.2181, 0.210869, 1.71736),
    (0.85922, 0.204805, None),
    (-51.95935, 0.052373, 1.54814),  # 10
    (0.90368, 0.162631, None),
    (-0.82289, 0.041347, 1.7618),
    (0.95715, 0.206734, 1.78831),
    (-0.81701, 0.002756, None),
    (1.46318, 0.121284, 1.78831),  # 15
    (-2.14293, 0.71784, None),  # 16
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
