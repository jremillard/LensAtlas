# Microscope relay lens, magnification 1, by Olympus

- lens: US5808791A/embodiment-2
- source: US5808791A
- example: Second embodiment, FIG. 9, in text.md
- type: microscope relay lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- magnification: -1
- numerical_aperture: 0.04
- object_field_mm: 22
- wavelength_um: 0.5876
- reading: AI

## Description

A relay for the inside of inverted microscopes, by Olympus, from the patent "Microscope apparatus".
It takes the first image of the microscope and makes a second one of the same size in front of the
eyepiece. On the way it makes a picture of the pupil of the objective at a place that can be
reached, where phase plates and similar parts can be put in. The light between the last two groups
is parallel, so their distance can be changed.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 20.9313 from surface 1.
- Stop: not given in the text. Use surface 12. No expected value depends on it.
- Numerical aperture at the object 0.04.
- Field: object heights up to 11.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 115.6537 | 5.2 | 1.60311/60.7 |  |
| 2 | -40.875 | 2.7 | 1.80518/25.43 |  |
| 3 | -132.1773 | 2.06 | air |  |
| 4 | 20.5389 | 7.11 | 1.744/44.73 |  |
| 5 | -239.3961 | 2.97 | 1.741/52.68 |  |
| 6 | 15.3642 | 109.996 | air |  |
| 7 | -379.9577 | 3.24 | 1.50847/60.83 |  |
| 8 | 38.1733 | 3.5841 | air |  |
| 9 | 44.4761 | 7.51 | 1.456/90.31 |  |
| 10 | -34.2314 | 3.04 | 1.50847/60.83 |  |
| 11 | -46.6517 | 65 | air |  |
| 12 | 54.9349 | 3 | 1.48749/70.2 |  |
| 13 | 278.88 | 0.3359 | air |  |
| 14 | 32.9209 | 6 | 1.72342/37.95 |  |
| 15 | -90.9349 | 2.6 | 1.7185/33.52 |  |
| 16 | 25.9272 | 151.5231 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification |  | -1 |  | 0.01 | printed | text |
| f_pupil_relay | focal length of the pupil relay lens | surfaces 1 to 6 | 159.361 | mm | 1.275 | printed | text |
| f_image_relay_1 | focal length of the first unit of the image relay lens | surfaces 7 to 11 | 158.205 | mm | 1.266 | printed | text |
| f_image_relay_2 | focal length of the second unit of the image relay lens | surfaces 12 to 16 | 180 | mm | 1.44 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint: the patent prints r_1 = 155.6537. With it the focal length of the pupil relay lens is
  219.0 instead of 159.361. With 115.6537, one digit changed, it is 159.36, so this is used.
- The last group is the same as in the first embodiment, except that r_17 (row 15) is printed as
  -90.349 (with the wrong name r_16) and not as -90.9349. A digit is missing, so -90.9349 is used.
- Stop: the pupil plane lies between the surfaces 11 and 12. The patent only gives limits for its
  place, 15 and 16.
- Magnification: the patent prints 1. The picture is upside down, so -1 is used.
- The object is the first image of the microscope, made by the objective and the imaging lens.
- The table was read by an AI from the text of the patent and traced before it was taken.
