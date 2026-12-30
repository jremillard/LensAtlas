"""Projection television lens with gap for a mirror, 41.01 mm F/4.5, embodiment 10. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    15: (102.52516, 3.43121e-08, 7.65024e-11, 1.05031e-14, 9.24494e-18),
    16: (-2000.0, 4.05307e-07, 5.41539e-11, 4.52024e-14, 5.34341e-18),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (214.09482, 18.0, 1.6968),  # 1
    (910.9298, 0.1, None),
    (193.62553, 5.0, 1.61293),
    (56.62424, 21.52, None),
    (358.74711, 4.0, 1.63854),  # 5
    (68.54356, 95.0, None),
    (275.62302, 14.0, 1.69894),
    (-114.80012, 3.31, None),
    (0.0, 60.7, None),
    (-56.84164, 4.34, 1.84666),  # 10
    (191.34903, 26.0, 1.6968),
    (-57.44741, 0.1, None),
    (122.68404, 23.0, 1.62299),
    (-141.10233, 0.1, None),
    (-509.36767, 3.0, 1.49154),  # 15
    (-1156.99893, 20.0, None),
    (0.0, 71.0, 1.5168),
    (0.0, 16.38352, None),  # 18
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
