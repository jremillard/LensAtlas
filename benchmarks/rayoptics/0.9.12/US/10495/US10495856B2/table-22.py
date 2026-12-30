"""Wide-angle lens with low distortion, 8 elements, 6.031 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.3  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, -8.3394108e-05, 9.7863401e-08, -1.8734545e-10),
    2: (-0.709, -3.9636432e-05, -1.3310784e-06, -1.0978353e-08),
    13: (0.0, 0.00071872384, 9.0672693e-06, 0.0),
    14: (-0.0176, 0.00088963655, 1.3829828e-05, 2.1285903e-07),
    15: (0.0, -0.00082144529, 5.384005e-06, 0.0),
    16: (0.0, -0.0012938119, 1.5619045e-05, -1.2720579e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (19.347, 2.06, 1.689),  # 1
    (6.533, 6.735, None),
    (0.0, 1.545, 1.593),
    (10.056, 5.272, None),
    (44.988, 5.394, 1.697),  # 5
    (-44.988, 0.206, None),
    (12.488, 3.644, 1.713),
    (0.0, 6.125, None),
    (0.0, 0.101, None),
    (31.556, 4.0, 1.593),  # 10
    (-4.532, 0.824, 1.728),
    (-16.829, 4.322, None),
    (-8.789, 1.718, 1.535),
    (-7.183, 0.206, None),
    (12.824, 2.936, 1.535),  # 15
    (16.539, 0.523, None),
    (0.0, 0.523, 1.517),
    (0.0, 2.06, None),
    (0.0, 0.824, 1.517),
    (0.0, 0.448, None),  # 20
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
