"""Camera lens, 5 elements, 9.4 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 5
EPD = 0.47  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    10: (0.0, 0.000356156, 3.16853e-09, 4.61305e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (19.2904, 7.1301, 1.85504),  # 1
    (31.5332, 0.25, None),
    (9.5862, 1.2, 1.48915),
    (3.3172, 3.6931, None),
    (0.0, 1.2117, None),  # 5
    (-7.4389, 1.2, 1.85504),
    (285.9688, 2.2502, 1.73234),
    (-5.8435, 0.15, None),
    (11.4711, 12.8153, 1.60548),
    (-13.4741, 2.75, None),  # 10
    (0.0, 1.0, 1.48915),
    (0.0, 3.820889, None),  # 12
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
