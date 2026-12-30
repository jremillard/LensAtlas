"""Retrofocus wide-angle lens, 10 elements, 17.34 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 0.87  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 2.53e-05, 1.505e-08, -2.012e-11, 2.102e-13),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (36.562, 2.5, 1.6968),  # 1
    (18.877, 6.76, None),
    (36.009, 5.31, 1.60311),
    (36.0, 0.16, None),
    (26.936, 1.5, 1.6968),  # 5
    (10.237, 7.52, None),
    (40.279, 12.62, 1.60342),
    (-15.661, 1.116, None),
    (-13.1, 1.0, 1.7725),
    (-27.485, 1.7, None),  # 10
    (87.301, 5.967, 1.69895),
    (-16.511, 1.0, 1.59551),
    (123.783, 1.788, None),
    (-56.858, 1.0, 1.92286),
    (27.983, 4.0, 1.48749),  # 15
    (-15.574, 0.15, None),
    (1652.078, 2.65, 1.7725),
    (-29.01, 36.61, None),  # 18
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
