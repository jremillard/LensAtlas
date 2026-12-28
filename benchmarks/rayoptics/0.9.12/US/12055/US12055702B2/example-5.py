"""US12055702B2/example-5: wide-angle lens, 7 elements, 1 mm, f/5.71. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
OBJECT_DISTANCE = 10.1
STOP = 6
EPD = 1 / 5.71

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.4292, (2.001, 29.13)),  # 1
    (0.8666, 0.3461, None),
    (10.1771, 0.4646, (1.99999, 21.5)),
    (2.0746, 0.8445, (1.94779, 17.61)),
    (-1.7349, 0.2769, None),  # 5
    (0.0, 0.0762, None),  # 6: stop
    (-13.8444, 0.4154, (2.05001, 20.9)),
    (1.7307, 1.0522, (1.50688, 78.94)),
    (-1.2452, 0.1384, None),
    (16.3244, 0.8445, (1.92967, 35.03)),  # 10
    (-1.7307, 0.3461, (2.05001, 20.9)),
    (-3.4853, 0.4462, None),
    (0.0, 3.0114, (1.5592, 53.92)),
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
