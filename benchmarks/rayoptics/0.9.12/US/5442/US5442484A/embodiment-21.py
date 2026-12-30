"""Projection television lens with gap for a mirror, 41 mm F/4.5, embodiment 21. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (43.136111, 1.08317e-07, -2.82015e-12, -2.40621e-17, 3.74139e-21),
    2: (-6.226369, 6.60407e-10, -1.18567e-13, -3.8626e-18, 1.55721e-21),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (817.8637, 23.95, 1.49154),  # 1
    (1132.0553, 0.99, None),
    (342.82557, 17.0, 1.6968),
    (3105.23658, 0.22, None),
    (4134.01653, 6.0, 1.61293),  # 5
    (58.61559, 16.88, None),
    (139.01296, 5.0, 1.63854),
    (65.3502, 104.43, None),
    (339.98114, 30.0, 1.80518),
    (-155.67589, 8.11, None),  # 10
    (0.0, 64.91, None),
    (-135.31259, 19.58, 1.80518),
    (77.61582, 23.0, 1.72916),
    (-103.27451, 0.2, None),
    (1141.72544, 17.28, 1.6968),  # 15
    (-229.34545, 0.2, None),
    (197.29088, 24.94, 1.6968),
    (17773.90764, 20.0, None),
    (0.0, 71.0, 1.5168),
    (0.0, 16.52178, None),  # 20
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
