"""US5532878A/embodiment-3: microscope objective, 14 elements, 2.67 mm, NA 1.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent

POSITIONS = {  # entrance pupil diameter, d8, d15
    1: (6.408, 0.4, 2.05),
    2: (6.408, 1.7, 0.75),
    3: (6.408, 2.05, 0.4),
}


def rows(d8, d15):
    """Radius (0 is flat), thickness, index."""
    return [
        (6.338, 2.1, 1.6165),  # 1
        (-9.97, 2.1, 1.6968),
        (4.517, 2.3, None),
        (-3.497, 4.076, 1.52682),
        (41.373, 5.227, 1.49782),  # 5
        (-7.077, d15, None),
        (-36.014, 1.0, 1.68893),
        (20.881, 6.3, 1.43388),
        (-7.295, 1.812, 1.744),
        (-12.297, 0.15, None),  # 10
        (19.4, 5.4, 1.43388),
        (-16.678, 1.2, 1.52944),
        (-43.0, d8, None),
        (9.275, 6.55, 1.49782),
        (-18.079, 0.9, 1.67163),  # 15
        (25.581, 0.1, None),
        (6.526, 2.85, 1.49782),
        (14.751, 0.05, None),
        (3.249, 3.166, 1.90265),
        (1.248, 0.75, 1.45847),  # 20
        (0.0, 0.23216, None),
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
