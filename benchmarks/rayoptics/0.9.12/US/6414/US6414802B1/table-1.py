"""Compact plastic camera lens, f = 10 mm, F/4.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.5  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 0.016073, -0.001518, 0.000291, -2.1617e-05),
    3: (0.0, -0.014628, -0.001961, 1.8097e-05, -5.8687e-05),
    5: (0.0, 0.046559, -0.000971, -4.3232e-05, 8.7316e-05),
    6: (0.0, 0.028145, -0.000172, -0.000283, 4.1117e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-3.064874, 2.400264, 1.492403),  # 1
    (-7.562037, 0.248357, None),
    (3.722346, 2.31384, 1.492403),
    (-3.051072, 0.500484, None),
    (-2.329861, 1.033262, 1.595772),  # 5
    (-7.191681, 5.0, None),
    (0.0, 0.8744, 1.519039),
    (0.0, 4.315274, None),  # 8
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
