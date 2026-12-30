"""Endoscope objective with two magnifications, embodiment 3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 4
EPD = 0.05  # no value depends on it

POSITIONS = {  # d7, d14, d19
    1: (1.53, 0.289, 0.0372395),
    2: (0.382, 1.423, 0.07104348),
}


def rows(d7, d14, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (0.0, 0.3053, 1.883),  # 1
        (1.1448, 0.5953, None),
        (0.0, 2.8619, 1.8061),
        (0.0, 0.4198, None),
        (-2.0996, 0.1908, 1.69895),  # 5
        (0.0, 0.7632, 1.51633),
        (-1.8687, d7, None),
        (3.6692, 1.9079, 1.755),
        (-2.8708, 0.6105, None),
        (-1.7515, 0.3053, 1.69895),  # 10
        (-5.0808, 0.1908, None),
        (8.6695, 0.9158, 1.72916),
        (-53.644, 0.0763, None),
        (0.0, d14, None),
        (0.0, 0.4732, 1.514),  # 15
        (0.0, 1.5263, None),
        (0.0, 0.6105, 1.51633),
        (0.0, 0.6105, 1.52),
        (0.0, d19, None),  # 19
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


def focal_length(opm):
    """1 / power, also if the last medium is not air."""
    return float(opm["analysis_results"]["parax_data"].fod.fl_obj)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
print(json.dumps(out))
