"""Camera lens, 7 elements. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.099  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7
    14: (-8.804, 0.001938, 0.0, -0.0001807, 0.0, 1.49e-06),
    15: (-99.0, 0.0, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (18.509, 0.901, 1.773),  # 1
    (4.71, 2.579, None),
    (21.005, 0.75, 1.744),
    (3.483, 2.901, None),
    (-5.561, 2.137, 1.487),  # 5
    (-8.948, 0.2, None),
    (6.861, 2.7, 1.808),
    (-40.197, 1.92, None),
    (0.0, 0.1, None),
    (5.956, 1.727, 1.744),  # 10
    (-3.807, 0.0, None),
    (-3.807, 0.7, 1.986),
    (62.535, 1.743, None),
    (6.301, 1.497, 1.751),
    (-176.789, 0.209, None),  # 15
    (0.0, 0.8, 1.517),
    (0.0, 2.737, None),  # 17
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, *terms],  # starts with r^1
            )
    opm.update_model()
    return opm


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
lens = build(ROWS)
out["bf"] = focus(lens)
print(json.dumps(out))
