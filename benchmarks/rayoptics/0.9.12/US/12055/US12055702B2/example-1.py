"""US12055702B2/example-1: wide-angle lens, 7 elements, 1 mm, f/5.42. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
OBJECT_DISTANCE = 10.1
STOP = 6
EPD = 1 / 5.42

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.4151, (1.883, 40.95)),  # 1
    (0.861, 0.3459, None),
    (0.0, 0.9685, (1.80518, 25.46)),
    (-1.2578, 0.8185, (1.59522, 67.73)),
    (-1.5718, 0.2591, None),  # 5
    (0.0, 0.0484, None),  # 6: stop
    (0.0, 0.4151, (1.95375, 32.32)),
    (1.4564, 1.2867, (1.497, 81.61)),
    (-1.4564, 0.1384, None),
    (0.0, 0.9685, (2.001, 29.13)),  # 10
    (-1.667, 0.3597, (1.94595, 17.98)),
    (-4.0092, 0.4987, None),
    (0.0, 3.0093, (1.5592, 53.92)),
]


def build(distance=1e10):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
    for number, (radius, thickness, glass) in enumerate(ROWS, start=1):
        sm.add_surface([radius, thickness, *(glass or ())])
        if number == STOP:
            sm.set_stop()
    opm.update_model()
    return opm


def first_order(opm):
    return opm["analysis_results"]["parax_data"].fod


# RayOptics gives the rear focal length. The image is in glass: divide by its index to get 1 / power.
lens = build(distance=OBJECT_DISTANCE)
out = {"f": first_order(lens).efl / 1.5592}
# From surface 12, with the plates and the glass before the image as thickness / index.
out["bf"] = first_order(build()).bfl / 1.5592 + sum(thickness for _, thickness, _ in ROWS[11:-1])
print(json.dumps(out))
