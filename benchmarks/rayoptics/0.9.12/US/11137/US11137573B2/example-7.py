"""Dot projector lens, 3 lenses, 3.64 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.18  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-13.9587, 0.80618, -0.75892, 1.9544, -2.8636, 3.1036, -17.204, 27.633),
    2: (-6.4175, 0.89737, -0.02051, 6.1155, -41.61, 306.05, -1095.0, 1316.4),
    3: (-47.0005, -0.17417, -0.14934, -5.2188, 42.122, -190.97, 464.83, -497.56),
    4: (-99.0, 0.46213, -1.3016, 2.4156, -2.5912, 0.79924, 0.60891, -0.34623),
    5: (-24.4065, -0.00894, -0.00017, 0.045942, -0.01939, -0.01884, 0.010944, -0.00178),
    6: (-0.016, 0.014138, 0.00035, 0.003498, 0.002828, -0.00138, 0.000803, 0.000497),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.8035, 0.6699, 1.53),  # 1
    (1.5399, 0.5479, None),
    (-2.6077, 0.3937, 1.53),
    (70.0519, 0.3828, None),
    (-2.9204, 0.9558, 1.81),  # 5
    (-1.3616, 0.05, None),
    (0.0, 500.0, None),  # 7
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
