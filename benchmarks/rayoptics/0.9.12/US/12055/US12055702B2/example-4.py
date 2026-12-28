"""US12055702B2/example-4: wide-angle lens, 7 elements, 1 mm, f/5.73. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
OBJECT_DISTANCE = 10.1
STOP = 6
EPD = 1 / 5.73

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (96.9417, 0.4293, (1.87627, 40.37)),  # 1
    (0.8527, 0.367, None),
    (-8.8396, 0.9832, (1.83769, 23.12)),
    (-1.3849, 0.9971, (1.92326, 35.67)),
    (-2.0269, 0.277, None),  # 5
    (0.0, 0.0485, None),  # 6: stop
    (-51.6758, 0.8447, (1.64553, 59.22)),
    (-1.7311, 0.5539, (2.01162, 26.37)),
    (-2.3964, 0.1385, None),
    (4.6969, 0.3462, (2.02196, 25.69)),  # 10
    (1.5388, 1.2325, (1.6094, 63.17)),
    (-2.5645, 0.427, None),
    (0.0, 3.0121, (1.5592, 53.92)),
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
