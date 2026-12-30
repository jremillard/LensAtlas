"""Miniature camera lens, 4 elements, 2.874 mm, f/3.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 0.14  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0348, 0.00323, 0.138, 0.0516, -2.95, 0.349, 44.5),
    4: (2.87, 0.191, -0.0883, 3.15, -4.04, -6.85, -0.751),
    5: (-5.52, -0.206, 0.0179, 0.00126, -0.0512, -0.0394, 0.0547),
    8: (3.91, -0.0939, -0.0338, 0.00985, 9.67e-05, -0.00365, 0.00051),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.879, 0.256, 1.5071),  # 1
    (0.0, 0.309, 1.4874),
    (0.0, 0.074, 1.5071),
    (1.416, 0.784, None),
    (3.214, 0.098, 1.5071),  # 5
    (0.0, 0.5, 1.8337),
    (0.0, 0.206, 1.5071),
    (4.295, 0.953, None),  # 8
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
