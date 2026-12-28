"""US12474559B2/example-1: microscope objective, 15 elements, 8 mm, NA 1.05. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent

POSITIONS = {  # entrance pupil diameter, d14
    1: (16.8, 1.331),
    2: (16.8, 1.4),
    3: (16.8, 1.472),
}


def rows(d14):
    """Radius (0 is flat), thickness, index."""
    return [
        (13.3821, 3.75, 1.85026),  # 1
        (48.0409, 1.3, 1.48749),
        (8.1158, 7.9, None),
        (-10.2318, 1.9, 1.73211),
        (32.9665, 5.6, 1.49782),  # 5
        (-11.3951, 0.2, None),
        (65.109, 4.5, 1.433852),
        (-15.3018, 1.0, 1.8),
        (-170.9939, d14, None),
        (26.3871, 6.7, 1.43425),  # 10
        (-17.3694, 1.2, 1.552981),
        (22.0759, 5.5, 1.49782),
        (-46.4149, 0.2, None),
        (110.9233, 4.2, 1.49782),
        (-28.0616, 0.2, None),  # 15
        (18.1464, 6.3, 1.433852),
        (-23.1069, 1.2, 1.60311),
        (340.9344, 0.2, None),
        (9.5255, 3.7, 1.65844),
        (19.7986, 0.2, None),  # 20
        (5.8782, 4.6, 2.10465),
        (1.6917, 1.0, 1.458504),
        (0.0, 0.82378, None),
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
