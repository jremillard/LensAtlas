"""US12055702B2/example-3: wide-angle lens, 7 elements, 1 mm, f/5.79. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
OBJECT_DISTANCE = 9.6
STOP = 6
EPD = 1 / 5.79

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.3276, (1.83006, 44.99)),  # 1
    (0.8651, 0.367, None),
    (27.0835, 0.9961, (1.66701, 32.36)),
    (-1.1915, 0.8519, (1.91038, 36.96)),
    (-2.6212, 0.2987, None),  # 5
    (0.0, 0.0459, None),  # 6: stop
    (26.2128, 0.9961, (1.69474, 48.91)),
    (-1.5419, 0.3932, (1.41999, 70)),
    (-2.6213, 0.1311, None),
    (3.142, 0.7995, (1.54471, 73.12)),  # 10
    (-1.6383, 0.3014, (1.99999, 18.55)),
    (-3.8808, 0.4047, None),
    (0.0, 2.8506, (1.5592, 53.92)),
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
