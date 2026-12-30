"""Camera lens, 12 elements, 1 mm, f/1.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A4, A6
    11: (-1.0, -0.013904948, -0.0015325255),
    22: (-1.0, -0.044054084, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.325, 0.13, 1.62),  # 1
    (1.42, 0.3685, None),
    (4.2, 0.1367, 1.625),
    (1.8, 0.3322, None),
    (-8.0, 0.214, 1.67),  # 5
    (-3.0, 0.02, None),
    (6.0, 0.088, 1.713),
    (1.108, 0.4781, None),
    (-1.0, 0.12, 1.67),
    (-1.3, 0.165, None),  # 10
    (4.5, 0.4113, 1.788),
    (-2.429, 0.206, None),
    (1.83, 0.3833, 1.744),
    (-13.15, 0.01, None),
    (5.68, 0.155, 1.795),  # 15
    (2.107, 0.661, None),
    (-3.12, 0.062, 1.805),
    (1.3, 0.4247, 1.52),
    (-9.69, 0.0044, None),
    (9.69, 0.1695, 1.72),  # 20
    (-3.55, 0.004, None),
    (5.12, 0.19597, 1.788),
    (-2.5472, 1.38442, None),  # 23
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
