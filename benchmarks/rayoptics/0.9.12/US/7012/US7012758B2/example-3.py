"""Wide-angle projection lens for a mirror chip, 10.27 mm, F/2.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 0.51  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    6: (-0.86672, -7.28644e-06, -4.40925e-09, -1.05076e-11),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (63.1684, 3.2, 1.6584),  # 1
    (35.0827, 11.1511, None),
    (62.5986, 2.5, 1.6969),
    (28.1171, 7.141, None),
    (35.4529, 3.0, 1.5305),  # 5
    (16.4013, 20.0, None),
    (0.0, 68.0, 1.5168),
    (0.0, 5.0, None),
    (144.486, 3.7698, 1.7859),
    (-127.033, 10.915, None),  # 10
    (44.023, 2.273, 1.834),
    (85.0514, 21.6281, None),
    (0.0, 5.2112, None),
    (-54.9227, 1.0, 1.8061),
    (22.8877, 3.7423, 1.4875),  # 15
    (-37.9554, 13.3324, None),
    (124.384, 1.2, 1.8061),
    (40.0839, 7.2286, 1.4875),
    (-35.8643, 0.2, None),
    (33.4548, 6.9521, 1.497),  # 20
    (-83.4014, 4.833, None),
    (0.0, 24.0, 1.5168),
    (0.0, 3.5, None),
    (0.0, 3.0, 1.5085),
    (0.0, 0.5, None),  # 25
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
