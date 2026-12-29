"""US9429740B2/fig-1: zoom tube lens system, 11 elements, 82.25 to 806.05 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 15

POSITIONS = {  # entrance pupil diameter (printed for the strongest magnification), a1, a2, a3, a4, a5
    1: (20.0, 104.97, 26.74, 15.21, 9.72, 32.45),
    2: (20.0, 116.96, 21.56, 34.48, 8.98, 7.2),
    3: (20.0, 74.54, 35.9, 68.44, 7.95, 2.25),
}


def rows(a1, a2, a3, a4, a5):
    """Radius (0 is flat), thickness, index."""
    return [
        (72.338, 5.6, 1.49846),  # 1
        (-39.524, 3.0, 1.56082),
        (-613.122, a1, None),
        (67.313, 6.0, 1.49846),
        (-22.548, 3.0, 1.79196),  # 5
        (-41.269, a2, None),
        (0.0, a3, None),
        (-39.524, 3.0, 1.79192),
        (-13.724, 0.1, None),
        (23.376, 3.2, 1.49846),  # 10
        (-8.786, 3.0, 1.91048),
        (150.56, 4.25, None),
        (20.834, 2.3, 1.49846),
        (-14.539, a4, None),
        (0.0, a5, None),  # 15
        (-6.541, 2.0, 1.88815),
        (-4.157, 1.5, 1.49846),
        (5.309, 20.19, None),
        (31.395, 3.9, 1.62508),
        (-31.395, 15.62, None),  # 20
    ]


def build(table, epd, distance=1e10):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
    for number, (radius, thickness, index) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, index] if index else [radius, thickness])
        if number == STOP:
            sm.set_stop()
    opm.update_model()
    return opm["analysis_results"]["parax_data"].fod


out = {}
for position, (epd, *spaces) in POSITIONS.items():
    lens = build(rows(*spaces), epd)
    out[f"f_{position}"] = float(lens.fl_obj)
print(json.dumps(out))
