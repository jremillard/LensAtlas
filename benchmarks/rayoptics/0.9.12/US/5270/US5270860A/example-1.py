"""US5270860A/example-1: microscope objective, 13 elements, 4.5 mm, NA 0.93. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent

POSITIONS = {  # entrance pupil diameter, d2, d5
    1: (8.37, 1.105, 1.132),
    2: (8.37, 1.679, 0.558),
    3: (8.37, 0.38, 1.857),
}


def rows(d2, d5):
    """Radius (0 is flat), thickness, index."""
    return [
        (6.4048, 2.1, 1.80518),  # 1
        (8.1822, 1.3, None),
        (38.7016, 1.2, 1.6134),
        (4.8421, 3.1711, None),
        (-5.1093, 1.0, 1.50847),  # 5
        (208.4228, 5.2, 1.56907),
        (-7.758, 0.3, None),
        (136.8173, 1.2, 1.5213),
        (11.8836, 7.6, 1.43875),
        (-8.1664, 1.2, 1.6134),  # 10
        (-30.1059, 0.2, None),
        (17.3464, 3.3, 1.43875),
        (-49.1, 0.2, None),
        (10.1918, 6.9, 1.56907),
        (-12.1967, 1.2, 1.6134),  # 15
        (31.9094, d5, None),
        (79.0395, 3.0, 1.43875),
        (-9.917, 1.0, 1.6134),
        (-55.8093, d2, None),
        (3.1015, 3.8173, 1.7865),  # 20
        (3.4694, 0.32175, None),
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
    if position == 1:  # the only setting with a printed focal length
        out[f"f_{position}"] = float(build(rows(*spaces), epd).fl_obj)
print(json.dumps(out))
