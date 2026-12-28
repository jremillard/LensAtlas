"""US5530590A/embodiment-2: microscope objective, 14 elements, 2.824 mm, NA 1.15. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent

POSITIONS = {  # entrance pupil diameter, d5, d15
    1: (6.4952, 0.65, 0.41),
    2: (6.4952, 0.53, 0.53),
    3: (6.4952, 0.406, 0.654),
}


def rows(d5, d15):
    """Radius (0 is flat), thickness, index."""
    return [
        (6.7268, 3.9834, 1.61293),  # 1
        (-61.3605, 2.6818, 1.52944),
        (3.0618, 1.6302, None),
        (-3.3067, 2.7028, 1.53375),
        (5.5518, 4.5, 1.456),  # 5
        (-5.8711, d15, None),
        (-62.6424, 1.1, 1.6134),
        (7.5754, 5.7, 1.43875),
        (-5.3285, 1.3, 1.755),
        (-17.1556, 0.3, None),  # 10
        (2102.5954, 3.86, 1.497),
        (-9.5172, 0.3, None),
        (9.8803, 5.39, 1.497),
        (-16.5142, 1.3, 1.6968),
        (7.08, 4.28, 1.43875),  # 15
        (-18.716, d5, None),
        (6.5066, 2.54, 1.56907),
        (17.8722, 0.2, None),
        (3.3272, 3.8518, 1.755),
        (1.2997, 0.355, 1.51633),  # 20
        (0.0, 0.27052, None),
    ]


def build(table, epd):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = 1e10
    for number, (radius, thickness, index) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, index] if index else [radius, thickness])
        if number == STOP:
            sm.set_stop()
    opm.update_model()
    return opm["analysis_results"]["parax_data"].fod


out = {}
for position, (epd, *spaces) in POSITIONS.items():
    if position == 2:  # the only setting with a printed focal length
        out[f"f_{position}"] = float(build(rows(*spaces), epd).fl_obj)
print(json.dumps(out))
