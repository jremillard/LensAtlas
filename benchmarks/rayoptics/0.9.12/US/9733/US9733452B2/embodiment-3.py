"""Miniature camera lens, 3 elements, 1.311 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 0.066  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (1.7206, -0.74912, 3.0527, -154.57, 2213.6, -18019.0, 55048.0),
    4: (-0.10243, -0.37511, -5.9026, -2.8241, 497.21, -2755.0, 4178.5),
    5: (-2.3651, -3.705, 2.8943, 236.47, -1194.4, 1490.2, 921.68),
    6: (-4.8653, -2.79, 12.612, -29.967, 199.81, -707.22, 804.47),
    7: (-0.22993, -2.0212, 0.85377, 11.985, -65.153, 129.59, -98.792),
    8: (-0.59393, -0.59987, 0.21012, -0.38023, 0.37351, -0.02375, -0.2224),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.0, None),  # 1
    (0.0, -0.001, None),
    (1.424, 0.547, 1.544),
    (-0.69, 0.203, None),
    (-0.257, 0.236, 1.651),  # 5
    (-0.463, 0.03, None),
    (0.701, 0.345, 1.544),
    (1.091, 0.12, None),
    (0.0, 0.145, 1.517),
    (0.0, 0.13, None),  # 10
    (0.0, 0.4, 1.517),
    (0.0, 0.045, None),  # 12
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
