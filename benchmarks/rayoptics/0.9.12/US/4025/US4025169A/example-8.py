"""Camera lens, 13 elements, 1 mm, f/1.33. RayOptics 0.9.12.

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
    24: (-1.0, -0.044054084, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.336, 0.1309, 1.623),  # 1
    (1.432, 0.3686, None),
    (4.212, 0.1366, 1.624),
    (1.728, 0.3222, None),
    (-9.305, 0.214, 1.641),  # 5
    (-2.823, 0.0196, None),
    (5.893, 0.0878, 1.713),
    (1.108, 0.4851, None),
    (-0.989, 0.1188, 1.661),
    (-1.278, 0.1647, None),  # 10
    (4.887, 0.116, 1.788),
    (0.0, 0.06819, None),
    (0.0, 0.1788, 1.788),
    (-2.29, 0.18821, None),
    (1.89, 0.371, 1.744),  # 15
    (-13.2, 0.0096, None),
    (5.682, 0.1554, 1.795),
    (2.105, 0.661, None),
    (-3.121, 0.0648, 1.805),
    (1.179, 0.3147, 1.51),  # 20
    (-6.05, 0.0044, None),
    (9.305, 0.15, 1.72),
    (-3.606, 0.0052, None),
    (5.12012, 0.196, 1.788),
    (-2.547, 1.38445, None),  # 25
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
