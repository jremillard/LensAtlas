"""US7126761B2/embodiment-1: zoom lens, 8 elements, 74 to 111 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
IMAGE_RADIUS = -240.0
STOP = 17

POSITIONS = {  # focal length, F-number, object distance, d4, d8, d14, d16; F/4 is assumed, no result depends on it
    1: (74.0, 4.0, 49.43, 6.1793, 6.0118, 16.5857, 15.4912),
    2: (83.25, 4.0, 46.397, 3.4688, 17.8272, 13.8438, 12.1612),
    3: (92.5, 4.0, 45.1714, 1.5004, 26.411, 9.246, 11.3692),
    4: (101.75, 4.0, 45.0, 0.1906, 33.2021, 4.5385, 10.7669),
    5: (111.0, 4.0, 45.0, 0.1, 38.498, 0.1, 10.0),
}


def rows(d4, d8, d14, d16):
    """Surfaces 1 to 17: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (53.61710222, 5.15352709, (1.751118, 32.0203)),  # 1
        (-55.3882785, 7.45299917, None),
        (-29.4021317, 3.0, (1.744823, 28.0118)),
        (153.3705502, d4, None),
        (38.00839083, 6.03659406, (1.491871, 69.9199)),  # 5
        (-165.678943, 2.20140471, None),
        (60.23046648, 3.0, (1.638997, 34.5361)),
        (29.8716607, d8, None),
        (-60.6051538, 3.0, (1.755201, 27.5795)),
        (168.0378757, 9.16794612, None),  # 10
        (4400.600764, 7.80822089, (1.62041, 60.3236)),
        (-42.2103158, 0.1, None),
        (114.0586817, 6.38130649, (1.724122, 46.4918)),
        (-115.481562, d14, None),
        (-109.0, 3.0, (1.755201, 27.5795)),  # 15
        (-259.447529, d16, None),
        (0.0, 240.0, None),  # 17: stop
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
    for number, (radius, thickness, glass) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, *(glass or ())])
        if number == STOP:
            sm.set_stop()
    sm.ifcs[-1].profile_cv = 1 / IMAGE_RADIUS
    opm.update_model()
    return opm


def first_order(opm):
    return opm["analysis_results"]["parax_data"].fod


out = {}
for position, (focal, f_number, distance, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number, distance=distance)
    out[f"f_{position}"] = first_order(lens).efl
print(json.dumps(out))
