"""Infrared lens, 3 elements, 1.192 mm, f/1.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 0.059  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (0.16561, -0.17783, 2.2848, -58.17, 537.83, -2308.1, 3479.8),
    4: (90.001, -0.38297, 7.717, -134.81, 1072.7, -3862.2, 4950.5),
    5: (-0.50677, 2.8597, -5.9554, -66.323, 1167.1, -4762.4, 6367.8),
    6: (-1.5487, -0.43135, 5.6008, -58.963, 344.46, -743.88, 509.56),
    7: (-11.929, 2.0091, -21.131, 114.19, -396.02, 740.75, -629.21),
    8: (-6.9879, -0.52294, 1.5078, -11.792, 32.929, -57.999, 44.847),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.002, None),  # 1
    (0.0, -0.002, None),
    (0.866, 0.398, 1.535),
    (-107.896, 0.215, None),
    (-0.412, 0.221, 1.6272),  # 5
    (-0.454, 0.03, None),
    (0.658, 0.256, 1.6272),
    (0.707, 0.379, None),
    (0.0, 0.21, 1.517),
    (0.0, 0.131, None),  # 10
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
