"""Miniature camera lens, 3 elements, 1.24 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 0.062  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (-1.9566, -0.54445, 1.2215, -7.7254, -622.92, -15113.0, 143330.0),
    4: (11.982, -2.8218, -2.2349, 21.695, 258.77, 1790.8, -4866.1),
    5: (-0.25128, -4.259, 56.898, 65.023, 361.31, -11856.0, 40487.0),
    6: (0.89298, -4.1282, 44.471, 2.9344, -253.3, -424.75, 3475.6),
    7: (-5.8224, -2.0766, 6.0519, -7.2777, -14.366, 33.116, -13.66),
    8: (-3.6944, -1.8624, 5.3892, -9.6768, 5.5155, 4.9208, -6.4993),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.0, None),  # 1
    (0.0, -0.025, None),
    (0.886, 0.331, 1.544),
    (-1.466, 0.121, None),
    (-0.421, 0.192, 1.651),  # 5
    (-0.694, 0.163, None),
    (0.477, 0.251, 1.535),
    (0.547, 0.34, None),
    (0.0, 0.21, 1.517),
    (0.0, 0.15, None),  # 10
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
