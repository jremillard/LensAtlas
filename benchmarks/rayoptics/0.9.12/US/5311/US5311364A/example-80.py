"""Scanner reading lens, 6 elements, 43 mm, f/3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.007367, 2.1035e-06, 6.70922e-09, -1.73856e-09, 3.48093e-11),
    10: (-0.037805, 1.64953e-06, -4.20483e-09, 2.42853e-11, -6.97238e-14),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (18.776, 5.92, 1.72916),  # 1
    (105.635, 2.206, 1.78472),
    (41.421, 0.1, None),
    (14.265, 3.171, 1.84666),
    (10.219, 10.222, None),  # 5
    (-9.228, 2.788, 1.74077),
    (-12.643, 0.1, None),
    (-128.4, 1.0, 1.68893),
    (69.461, 5.488, 1.72916),
    (-20.696, 27.811, None),  # 10
    (0.0, 0.7, 1.51633),
    (0.0, 1.134001, None),  # 12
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
