"""US12055702B2/example-7: wide-angle lens, 7 elements, 1 mm, f/5.76. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
OBJECT_DISTANCE = 9.7
STOP = 6
EPD = 1 / 5.76

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.3324, (1.72574, 55.21)),  # 1
    (0.8693, 0.3524, None),
    (6.9422, 0.4255, (2, 28)),
    (1.2088, 0.9839, (1.79711, 25.14)),
    (-10.494, 0.2792, None),  # 5
    (0.0, 0.113, None),  # 6: stop
    (-10.2233, 0.9573, (1.77521, 50.48)),
    (-1.3297, 0.3058, (1.42, 70)),
    (-1.8995, 0.133, None),
    (3.5391, 0.8244, (1.6284, 60.25)),  # 10
    (-1.6416, 0.3058, (1.99999, 19.62)),
    (-3.5769, 0.4243, None),
    (0.0, 2.892, (1.5592, 53.92)),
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
