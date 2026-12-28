"""US12474559B2/example-3: microscope objective, 16 elements, 10 mm, NA 1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent

POSITIONS = {  # entrance pupil diameter, d16
    1: (20.0, 1.75),
    2: (20.0, 1.8),
    3: (20.0, 1.851),
}


def rows(d16):
    """Radius (0 is flat), thickness, index."""
    return [
        (17.0332, 4.5, 1.90265),  # 1
        (73.7506, 2.0, 1.517417),
        (10.3253, 8.8, None),
        (-12.1997, 1.5, 1.673),
        (-68.9365, 4.3, 1.49782),  # 5
        (-13.0672, 0.2, None),
        (42.7005, 5.3, 1.433852),
        (-12.5824, 1.0, 1.816),
        (-200.0, d16, None),
        (94.0194, 2.3, 1.456),  # 10
        (-73.2814, 0.2, None),
        (44.6855, 5.5, 1.43425),
        (-15.8237, 1.2, 1.552981),
        (27.2959, 5.0, 1.49782),
        (-28.123, 0.2, None),  # 15
        (14076.0352, 1.0, 1.552981),
        (20.2957, 5.15, 1.49782),
        (-32.7855, 0.2, None),
        (16.2567, 3.6, 1.56907),
        (139.9761, 0.2, None),  # 20
        (9.2937, 3.0, 1.49782),
        (15.7704, 0.2, None),
        (6.6973, 5.1, 2.07141),
        (1.6917, 0.8, 1.458504),
        (0.0, 0.68135, None),  # 25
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
