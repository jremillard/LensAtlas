"""Camera lens, 7 elements, 2.673 mm, f/1.83. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.13  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (0.0, 0.0023156276, -3.6344213e-05, 2.8306112e-07, 1.3077852e-09, -1.3743541e-11, 1.5218248e-13),
    4: (0.0, 0.0024638836, -3.2011495e-05, 2.3595106e-07, -2.0940165e-08, 3.4937713e-10, 8.5215433e-12),
    13: (0.21829796, -0.00082730871, -2.2275287e-05, -9.6586968e-07, -1.3710673e-08, 3.7150559e-10, 3.4637898e-11),
    14: (1.9080438, -0.00022884181, -6.3562126e-05, -1.9807239e-07, -1.6277323e-07, -1.0992431e-09, 6.1481692e-10),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (23.14014, 1.0, 1.651),  # 1
    (8.08847, 5.567, None),
    (-8.72203, 1.186, 1.5831),
    (-10.73572, 0.293, None),
    (-29.40532, 1.274, 1.618),  # 5
    (4.98199, 1.447, None),
    (118.39558, 3.791, 1.8081),
    (-10.91943, 1.894, None),
    (0.0, 1.516, None),
    (8.0263, 1.795, 1.9591),  # 10
    (4.48, 5.571, 1.5952),
    (-6.70166, 0.127, None),
    (5.79762, 3.111, 1.5831),
    (7.83168, 1.702, None),
    (0.0, 0.4, 1.5168),  # 15
    (0.0, 0.785, None),
    (0.0, 0.5, 1.5168),
    (0.0, 0.55, None),  # 18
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
