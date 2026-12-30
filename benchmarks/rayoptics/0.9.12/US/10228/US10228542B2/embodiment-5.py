"""Infrared lens, 4 elements, 4.403 mm, f/2.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 4
EPD = 0.22  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (0.034283, 0.00011032, 0.0047704, -0.0029726, 0.0029195, 2.6712e-05),
    3: (-8.7586, 0.018469, -0.010791, -0.0086025, 0.02348, -0.022376),
    5: (-58.159, -0.025303, -0.063546, -0.018315, 0.06539, -0.042075),
    6: (-19.89, -0.029337, -0.017596, 0.0034571, 0.006271, 0.011995),
    7: (-36.186, -0.038366, 0.0051598, -0.012022, -0.00040816, 0.0019043),
    8: (-0.91698, 0.068827, -0.0241, 0.010584, -0.0020709, 9.4568e-05),
    9: (-5.5972, -0.015878, 0.008691, -0.00026359, -0.00020253, 1.7584e-05),
    10: (3.7657, -0.039438, 0.0094188, -0.0019771, 0.00022033, -1.0637e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.0, None),  # 1
    (1.595, 0.89, 1.5364),
    (3.355, 0.121, None),
    (0.0, 0.156, None),
    (5.024, 0.365, 1.6291),  # 5
    (5.206, 0.47, None),
    (-9.806, 1.467, 1.6162),
    (-1.6, 0.468, None),
    (-1.667, 0.445, 1.6291),
    (6.097, 0.544, None),  # 10
    (0.0, 0.3, 1.51),
    (0.0, 0.075, None),  # 12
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
