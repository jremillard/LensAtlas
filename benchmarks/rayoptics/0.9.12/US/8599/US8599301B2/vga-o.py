"""Camera lens on a curved detector, 1.5 mm, f/1.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.078  # no value depends on it

ASPHERES = {  # surface: K, A2, A4, A6, A8, A10
    1: (0.0, 0.0, 0.2251, -0.4312, 0.6812, -0.02185),
    2: (0.0, 0.0, -1.058, 0.3286, 0.5144, -5.988),
    3: (0.0, 0.4507, -2.593, -6.754, 30.26, -61.12),
    4: (0.0, 0.8961, -1.116, -1.168, -0.6283, -51.1),
    5: (0.0, 0.0, 1.013, 11.46, -68.49, 104.9),
    6: (0.0, 0.0, -7.726, 39.23, -105.7, 121.0),
    7: (0.0, 0.5406, -0.4182, -3.808, 10.73, -8.11),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.87115, 0.2628, 1.37),  # 1
    (0.69471, 0.49072, 1.62),
    (0.59367, 0.09297, 1.37),
    (1.07164, 0.3541, 1.62),
    (1.8602, 0.68, 1.37),  # 5
    (-1.1947, 0.14803, 1.62),
    (43.6942, 0.19416, 1.37),  # 7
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
                coefs=[*terms],  # starts with r^2
            )
    opm.update_model()
    return opm


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
lens = build(ROWS)
out["image"] = focus(lens)
print(json.dumps(out))
