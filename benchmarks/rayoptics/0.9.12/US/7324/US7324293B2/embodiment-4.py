"""Camera lens, 8 elements, 20.6 mm, f/3.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, 3.1989e-05, -3.2959e-08, 1.162e-09),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (35.085, 2.36, 1.66672),  # 1
    (132.629, 0.1, None),
    (17.984, 1.2, 1.778),
    (7.824, 4.57, None),
    (46.388, 1.2, 1.788),  # 5
    (9.486, 1.81, None),
    (15.715, 2.93, 1.76182),
    (-54.289, 4.94, None),
    (247.462, 2.18, 1.58313),
    (-22.838, 1.5, 1.80518),  # 10
    (34.59, 0.82, None),
    (-192.776, 2.87, 1.497),
    (-10.72, 0.1, None),
    (-74.221, 1.94, 1.6968),
    (-20.527, 37.558903, None),  # 15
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
