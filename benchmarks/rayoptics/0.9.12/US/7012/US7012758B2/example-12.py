"""Wide-angle projection lens for a mirror chip, 10.25 mm, F/2.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.51  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-9.11349, 3.53494e-06, -1.22211e-09, 1.0867e-12, -3.38402e-16),
    4: (-2.075, 1.9695e-06, 1.14573e-09, -4.05748e-13, -7.58541e-16),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (96.2207, 5.0, 1.5891),  # 1
    (44.0825, 8.6751, None),
    (45.7905, 4.0, 1.493),
    (24.2511, 21.3972, None),
    (-18743.8, 2.9, 1.5891),  # 5
    (39.9613, 99.8865, None),
    (95.5649, 4.535, 1.7433),
    (-194.505, 0.2012, None),
    (56.7573, 2.0, 1.7552),
    (71.0455, 34.2892, None),  # 10
    (0.0, 6.9464, None),
    (208.69, 3.0021, 1.5891),
    (-21.4703, 1.0286, 1.8061),
    (121.913, 14.048, None),
    (-177.461, 1.8, 1.8061),  # 15
    (38.73, 7.5015, 1.4875),
    (-40.0741, 0.2, None),
    (161.255, 3.7751, 1.4875),
    (-76.2565, 0.2, None),
    (48.1513, 7.5779, 1.4875),  # 20
    (-56.052, 7.1, None),
    (0.0, 38.0, 1.6074),
    (0.0, 3.0, None),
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
