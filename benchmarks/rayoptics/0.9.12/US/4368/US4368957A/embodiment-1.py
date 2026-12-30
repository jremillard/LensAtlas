"""Disc objective for an argon laser, NA 0.75. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 488.0  # nm
STOP = 1  # not given in the patent
EPD = 0.45  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (32.7044, 3.6079, 1.522241972243136),  # 1
    (-15.0488, 1.8101, None),
    (-11.9675, 1.5351, 1.7741863477262751),
    (-38.3523, 1.7724, None),
    (10.1568, 4.4491, 1.50289),  # 5
    (-14.1338, 2.7381, 1.7741863477262751),
    (-38.4148, 2.1824, None),
    (4.8765, 3.7852, 1.75549),
    (7.8559, 1.8934, None),
    (0.0, 1.2, 1.4977),  # 10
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
