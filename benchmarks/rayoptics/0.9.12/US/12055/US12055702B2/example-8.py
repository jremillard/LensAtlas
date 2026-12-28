"""US12055702B2/example-8: wide-angle lens, 7 elements, 1 mm, f/5.77. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
OBJECT_DISTANCE = 10.0
STOP = 6
EPD = 1 / 5.77

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (96.295, 0.4952, (1.73921, 54.08)),  # 1
    (0.7512, 0.4815, None),
    (17.3603, 0.619, (2.00001, 23.92)),
    (1.7195, 1.1143, (1.63, 35)),
    (-1.3756, 0.2063, None),  # 5
    (0.0, 0.0481, None),  # 6: stop
    (-9.3206, 0.7016, (2.00001, 15)),
    (-2.3136, 0.8254, (2.05001, 20.9)),
    (-3.2882, 0.1376, None),
    (3.9395, 0.3439, (2.05, 12.5)),  # 10
    (1.6879, 1.0455, (1.5925, 65.77)),
    (-3.0623, 0.43, None),
    (0.0, 2.992, (1.5592, 53.92)),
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
